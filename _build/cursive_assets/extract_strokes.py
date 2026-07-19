# Extract stroke centerlines + directions from Playpen Sans Hebrew glyphs.
# Output: strokes.json (paths in pixel space), glyph_<i>.png (light underlay), debug.png (contact sheet)
import json, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from skimage.morphology import skeletonize

FONT = os.path.expanduser("~/.fonts/KtavYadCLM-Bold.ttf")  # BoldItalic: thickest available for tracing
SIZE = 420
PAD = 46
LETTERS = list("אבגדהוזחטיכךלמםנןסעפףצץקרשת")

# per-letter tweaks, set after inspecting debug sheet:
# 'rev': {comp_index: True} reverse that stroke's direction
# 'order': [new component order]  (components are pre-sorted top-right-first)
OVERRIDES = json.load(open("overrides2.json")) if os.path.exists("overrides2.json") else {}

font = ImageFont.truetype(FONT, SIZE)

SHEAR = 0.4265  # tan(23.1 deg) — de-slant the italic-only face upright about the baseline

def render(ch):
    img = Image.new("L", (SIZE*3, SIZE*3), 0)
    d = ImageDraw.Draw(img)
    d.text((SIZE, SIZE), ch, font=font, fill=255)
    arr = np.array(img) > 128
    # de-slant: per-row shift about the baseline (x' = x + SHEAR*(y - base))
    ascent0, _ = font.getmetrics()
    base_y = SIZE + ascent0
    up = np.zeros_like(arr)
    W3 = arr.shape[1]
    for y in range(arr.shape[0]):
        dx = int(round(SHEAR * (y - base_y)))
        if dx >= 0:
            up[y, dx:] = arr[y, :W3-dx]
        else:
            up[y, :W3+dx] = arr[y, -dx:]
    arr = up
    from scipy.ndimage import binary_dilation
    arr = binary_dilation(arr, iterations=4)  # thicken hairline strokes to marker weight
    ys, xs = np.where(arr)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    crop = arr[y0-0:y1+1, x0-0:x1+1]
    h, w = crop.shape
    canvas = np.zeros((h + 2*PAD, w + 2*PAD), bool)
    canvas[PAD:PAD+h, PAD:PAD+w] = crop
    ascent, _ = font.getmetrics()
    base = SIZE + ascent - y0 + PAD   # baseline y in canvas px
    return canvas, base

def neighbors(p, S):
    y, x = p
    out = []
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dy==dx==0: continue
            q = (y+dy, x+dx)
            if 0 <= q[0] < S.shape[0] and 0 <= q[1] < S.shape[1] and S[q]:
                out.append(q)
    return out

def prune_spurs(S, max_len=14):
    """Iteratively remove short dangling branches (skeletonization artifacts
    at rounded corners) so walks follow the true pen path."""
    S = S.copy()
    changed = True
    while changed:
        changed = False
        pts = list(zip(*np.where(S)))
        deg = {p: len(neighbors(p, S)) for p in pts}
        for p in pts:
            if deg.get(p) != 1: continue
            branch = [p]; cur = p; prev = None
            while True:
                nbrs = [n for n in neighbors(cur, S) if n != prev]
                if len(neighbors(cur, S)) >= 3 or not nbrs:
                    break
                prev, cur = cur, nbrs[0]
                branch.append(cur)
                if len(branch) > max_len: break
            if len(branch) <= max_len and len(neighbors(cur, S)) >= 3:
                for q in branch[:-1]:
                    S[q] = False
                changed = True
    return S

def trace_all(S):
    """Trace skeleton S into one or more pen-stroke paths, consuming all edges.
    Crossing strokes (X junctions, e.g. classic alef) yield separate paths via
    straightest-continuation preference."""
    pts = list(zip(*np.where(S)))
    if not pts: return []
    deg = {p: len(neighbors(p, S)) for p in pts}
    used = set()
    def walk(start, force_right=False):
        path = [start]; cur = start; prev_dir = None
        while True:
            nbrs = [n for n in neighbors(cur, S) if (cur, n) not in used]
            if not nbrs: break
            if prev_dir is None:
                if force_right: nbrs.sort(key=lambda n: -(n[1]-cur[1]))
                nxt = nbrs[0]
            else:
                def ang(n):
                    v = (n[0]-cur[0], n[1]-cur[1])
                    return -(v[0]*prev_dir[0] + v[1]*prev_dir[1]) / (math.hypot(*v) or 1)
                nbrs.sort(key=ang)
                nxt = nbrs[0]
            used.add((cur, nxt)); used.add((nxt, cur))
            path.append(nxt)
            prev_dir = (nxt[0]-cur[0], nxt[1]-cur[1])
            cur = nxt
            if cur == start and prev_dir is not None and len(path) > 8 and deg[start] <= 2:
                break
        return path
    paths = []
    while True:
        free_ends = [p for p in pts if deg[p] == 1 and
                     any((p, n) not in used for n in neighbors(p, S))]
        if free_ends:
            start = min(free_ends, key=lambda p: p[0] - 0.35*p[1])
            paths.append(walk(start))
            continue
        # leftover cycles
        cyc = [p for p in pts if any((p, n) not in used for n in neighbors(p, S))]
        if not cyc: break
        start = min(cyc, key=lambda p: (p[0], -p[1]))
        paths.append(walk(start, force_right=True))
    paths = [p for p in paths if len(p) >= 10]
    return merge_continuations(paths)

def _dirv(a, b):
    d = (b[0]-a[0], b[1]-a[1]); n = math.hypot(*d) or 1
    return (d[0]/n, d[1]/n)

def merge_continuations(paths, join_px=9, k=6):
    """Rejoin walk fragments stranded at self-crossing junctions: if one path's
    end coincides with another's end/start and directions continue smoothly,
    they are the same pen stroke."""
    def ends(p): return p[0], p[-1]
    changed = True
    while changed and len(paths) > 1:
        changed = False
        best = None
        for i in range(len(paths)):
            for j in range(len(paths)):
                if i == j: continue
                A, B = paths[i], paths[j]
                # candidate: A's tail joins B's head (possibly reversing B)
                for rev in (False, True):
                    Bb = B[::-1] if rev else B
                    ga, gb = A[-1], Bb[0]
                    if math.hypot(ga[0]-gb[0], ga[1]-gb[1]) > join_px: continue
                    da = _dirv(A[-min(k,len(A)-1)-1], A[-1])
                    db = _dirv(Bb[0], Bb[min(k, len(Bb)-1)])
                    dot = da[0]*db[0] + da[1]*db[1]
                    if best is None or dot > best[0]:
                        best = (dot, i, j, rev)
        if best and best[0] > -0.55:  # allow sharp in-stroke corners (dalet, gimel)
            _, i, j, rev = best
            B = paths[j][::-1] if rev else paths[j]
            merged = paths[i] + B
            paths = [p for q, p in enumerate(paths) if q not in (i, j)] + [merged]
            changed = True
    # end-to-mid: rejoin stranded fragments — attached loops (both ends touch
    # another path) insert once; dangling branches (one end) are pen cusps (out-and-back)
    changed = True
    while changed and len(paths) > 1:
        changed = False
        for pi in range(len(paths)):
            for pj in range(len(paths)):
                if pi == pj: continue
                A, B = paths[pi], paths[pj]
                closed = math.hypot(B[0][0]-B[-1][0], B[0][1]-B[-1][1]) <= 3
                if closed and len(B) > 8:
                    # rotate cycle so it starts at its closest approach to A
                    bi = min(range(len(B)),
                             key=lambda k: min(math.hypot(A[i][0]-B[k][0], A[i][1]-B[k][1])
                                               for i in range(0, len(A), 2)))
                    B = B[bi:] + B[1:bi+1]
                for rev in (False, True):
                    Bb = B[::-1] if rev else B
                    jp, jq = Bb[0], Bb[-1]
                    dh, i = min((math.hypot(A[i][0]-jp[0], A[i][1]-jp[1]), i)
                                for i in range(len(A)))
                    dt, i2 = min((math.hypot(A[i][0]-jq[0], A[i][1]-jq[1]), i)
                                 for i in range(len(A)))
                    if dh <= 9 and dt <= 9:
                        if i > i2:
                            Bb = Bb[::-1]; i, i2 = i2, i
                        paths[pi] = A[:i+1] + Bb + A[i2:]
                        paths.pop(pj)
                        changed = True
                        break
                    if dh <= 9 and len(Bb) < len(A):
                        paths[pi] = A[:i+1] + Bb + Bb[::-1] + A[i:]
                        paths.pop(pj)
                        changed = True
                        break
                if changed: break
            if changed: break
    return paths

def rdp(points, eps):
    if len(points) < 3: return points
    def pld(p, a, b):
        (ay,ax),(by,bx),(py,px) = a,b,p
        if (ay,ax)==(by,bx): return math.hypot(py-ay, px-ax)
        t = max(0, min(1, ((py-ay)*(by-ay)+(px-ax)*(bx-ax)) / ((by-ay)**2+(bx-ax)**2)))
        return math.hypot(py-(ay+t*(by-ay)), px-(ax+t*(bx-ax)))
    dmax, idx = 0, 0
    for i in range(1, len(points)-1):
        d = pld(points[i], points[0], points[-1])
        if d > dmax: dmax, idx = d, i
    if dmax > eps:
        return rdp(points[:idx+1], eps)[:-1] + rdp(points[idx:], eps)
    return [points[0], points[-1]]

def chaikin(pts, n=2):
    for _ in range(n):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out.append((0.75*a[0]+0.25*b[0], 0.75*a[1]+0.25*b[1]))
            out.append((0.25*a[0]+0.75*b[0], 0.25*a[1]+0.75*b[1]))
        out.append(pts[-1])
        pts = out
    return pts

result = {}
tiles = []
for i, ch in enumerate(LETTERS):
    mask, base = render(ch)
    lab, n = ndimage.label(mask, structure=np.ones((3,3)))
    ov = OVERRIDES.get(ch, {})
    comps = []
    for c in range(1, n+1):
        m = lab == c
        if m.sum() < 120: continue  # specks (dilated)
        sk = skeletonize(m)
        sk = prune_spurs(sk, max_len=14)
        for path in trace_all(sk):
            if len(comps) in ov.get("stub_last", []):
                ji = next((k for k, p in enumerate(path) if len(neighbors(p, sk)) >= 3), None)
                if ji:
                    path = path[ji:] + path[:ji+1][::-1]
            pts = rdp(path, 2.5)
            pts = chaikin([(float(y), float(x)) for y, x in pts])
            comps.append({"pts": [[round(x,1), round(y,1)] for y, x in pts],
                          "start_score": path[0][0] - 0.35*path[0][1]})
    comps.sort(key=lambda c: c["start_score"])
    if "order" in ov and len(ov["order"]) == len(comps):
        comps = [comps[j] for j in ov["order"]]
    for j, flag in ov.get("rev", {}).items():
        if flag and int(j) < len(comps):
            comps[int(j)]["pts"] = comps[int(j)]["pts"][::-1]
    H, W = mask.shape
    result[ch] = {"w": W, "h": H, "base": int(base), "em": 420, "strokes": [c["pts"] for c in comps]}
    # underlay png (light blue tint)
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[mask] = (201, 217, 236, 255)
    Image.fromarray(rgba).save(f"glyph_{i:02d}.png")
    # debug tile
    tile = Image.new("RGB", (W, H), "white")
    td = ImageDraw.Draw(tile)
    px = np.zeros((H, W, 3), np.uint8); px[:] = 255
    px[mask] = (225, 232, 240)
    tile = Image.fromarray(px); td = ImageDraw.Draw(tile)
    palette = [((30,80,200),(220,40,40)), ((20,140,60),(240,150,0))]  # stroke1 blue->red, stroke2 green->orange
    for si, c in enumerate(comps):
        pts = c["pts"]; L = len(pts)
        c0, c1 = palette[min(si,1)]
        for k in range(L-1):
            t = k/(L-1)
            col = tuple(int(c0[m]+(c1[m]-c0[m])*t) for m in range(3))
            td.line([tuple(pts[k]), tuple(pts[k+1])], fill=col, width=7)
        r = max(7, min(11, int(min(W, H)*0.04)))
        td.ellipse([pts[0][0]-r, pts[0][1]-r, pts[0][0]+r, pts[0][1]+r], fill=(20,160,70))
    tiles.append((ch, tile))

json.dump(result, open("strokes.json","w"), ensure_ascii=False)

# contact sheet
cols, T = 7, 190
rows = math.ceil(len(tiles)/cols)
sheet = Image.new("RGB", (cols*T, rows*(T+20)), "white")
sd = ImageDraw.Draw(sheet)
for i, (ch, tile) in enumerate(tiles):
    tile.thumbnail((T-8, T-8))
    x, y = (i%cols)*T, (i//cols)*(T+20)
    sheet.paste(tile, (x+4, y+4))
    sd.text((x+T//2-10, y+T-2), f"{i}", fill=(0,0,0))
sheet.save("debug.png")
print("letters:", len(result))
