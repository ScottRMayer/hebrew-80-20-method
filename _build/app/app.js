/* ===== The 80/20 Hebrew Method — interactive app ===== */
(function () {
  "use strict";

  var VIEWS = JSON.parse(document.getElementById("viewdata").textContent);
  var BY = {};
  VIEWS.forEach(function (v) { BY[v.slug] = v; });

  var SEQ = VIEWS.filter(function (v) {
    return ["start", "part", "day", "gauntlet"].indexOf(v.type) >= 0;
  }).map(function (v) { return v.slug; });

  var LS_START = "h8020_start";
  var LS_DONE = "h8020_done";

  function getStart() { return localStorage.getItem(LS_START) || ""; }
  function setStart(v) { if (v) localStorage.setItem(LS_START, v); else localStorage.removeItem(LS_START); }
  function getDone() { try { return JSON.parse(localStorage.getItem(LS_DONE) || "{}"); } catch (e) { return {}; } }
  function setDone(o) { localStorage.setItem(LS_DONE, JSON.stringify(o)); }

  function parseISO(s) { if (!s) return null; var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return x; }
  function studyOffset(n) { return Math.floor((n - 1) / 6) * 7 + ((n - 1) % 6); }
  var GAUNTLET_OFFSET = 91; // the Sunday after the 13th study week
  function dateForDay(n) {
    var st = parseISO(getStart()); if (!st) return null;
    return addDays(st, n <= 78 ? studyOffset(n) : GAUNTLET_OFFSET);
  }
  function dateForGauntlet() { var st = parseISO(getStart()); return st ? addDays(st, GAUNTLET_OFFSET) : null; }
  function midnight(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
  function today() { return midnight(new Date()); }
  function fmt(d) { return d.toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric", year: "numeric" }); }
  function fmtLong(d) { return d.toLocaleDateString(undefined, { weekday: "long", month: "short", day: "numeric", year: "numeric" }); }
  function dayDiff(d) { return Math.round((midnight(d) - today()) / 86400000); }

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function txt(h) { var d = document.createElement("div"); d.innerHTML = h || ""; return d.textContent.trim(); }
  function esc(s) { return String(s).replace(/[&<>]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]; }); }

  function partNames(p) {
    return ({ 1: "Part 1 · Foundation", 2: "Part 2 · Engine", 3: "Part 3 · Volume", 4: "Part 4 · Gauntlet Prep" })[p];
  }
  function dayInPart(d, p) {
    return (p === 1 && d >= 1 && d <= 18) || (p === 2 && d >= 19 && d <= 42) ||
           (p === 3 && d >= 43 && d <= 60) || (p === 4 && d >= 61 && d <= 78);
  }

  function buildSidebar() {
    var nav = document.getElementById("nav");
    nav.innerHTML = "";

    nav.appendChild(group("Getting Started", function (sub) {
      VIEWS.filter(function (v) { return v.type === "start"; }).forEach(function (v) { sub.appendChild(simpleLink(v)); });
    }));

    VIEWS.filter(function (v) { return v.type === "part"; }).forEach(function (pv) {
      var days = VIEWS.filter(function (v) { return v.type === "day" && dayInPart(v.day, pv.part); });
      nav.appendChild(group(partNames(pv.part), function (sub) {
        var head = el("a", "navlink");
        head.href = "#" + pv.slug; head.dataset.slug = pv.slug;
        head.innerHTML = "<span>Overview · " + esc(txt(pv.title)) + "</span>";
        sub.appendChild(head);
        var curWeek = null;
        days.forEach(function (v) {
          if (v.week !== curWeek) { curWeek = v.week; sub.appendChild(el("div", "wklabel", "Week " + curWeek)); }
          sub.appendChild(dayLink(v));
        });
      }));
    });

    var g = BY["gauntlet"];
    if (g) nav.appendChild(group("The Finale", function (sub) { sub.appendChild(dayLink(g)); }));

    nav.appendChild(group("References", function (sub) {
      var about = BY["about"]; if (about) sub.appendChild(simpleLink(about));
      VIEWS.filter(function (v) { return v.type === "ref"; }).forEach(function (v) { sub.appendChild(simpleLink(v)); });
    }));
  }

  function group(label, fill) {
    var g = el("div", "navgroup");
    var h = el("button", "navhead", esc(label) + "<span class='chev'>▾</span>");
    h.addEventListener("click", function () { g.classList.toggle("collapsed"); });
    var sub = el("div", "navsub");
    fill(sub);
    g.appendChild(h); g.appendChild(sub);
    return g;
  }

  function simpleLink(v) {
    var a = el("a", "navlink");
    a.href = "#" + v.slug; a.dataset.slug = v.slug;
    a.innerHTML = "<span>" + esc(txt(v.title)) + "</span>";
    return a;
  }

  function dayLink(v) {
    var a = el("a", "navday");
    a.href = "#" + v.slug; a.dataset.slug = v.slug; a.dataset.day = v.day;
    var badge = v.badge === "tutor" ? "<span class='badge-mini tutor'>Tutor</span>"
              : v.badge === "mock" ? "<span class='badge-mini mock'>Mock</span>" : "";
    a.innerHTML =
      "<span class='nd-dot'></span>" +
      "<span class='nd-num'>" + (v.day === 90 ? "★" : v.day) + "</span>" +
      "<span class='nd-body'><span class='nd-title'>" + esc(txt(v.subtitle || v.title)) + badge +
      "</span><span class='nd-date'></span></span>";
    return a;
  }

  function refreshNav() {
    var hasStart = !!getStart();
    var done = getDone();
    var t = today();
    document.querySelectorAll("a.navday").forEach(function (a) {
      var n = +a.dataset.day;
      var dateEl = a.querySelector(".nd-date");
      a.classList.toggle("done", !!done[n]);
      a.classList.remove("today");
      if (hasStart) {
        var d = (n === 90) ? dateForGauntlet() : dateForDay(n);
        if (d) {
          dateEl.textContent = fmt(d);
          if (midnight(d).getTime() === t.getTime()) a.classList.add("today");
        }
      } else { dateEl.textContent = ""; }
    });
    var total = 78, doneCount = 0;
    for (var k in done) { if (done[k] && +k <= 78) doneCount++; }
    var pct = Math.round(doneCount / total * 100);
    document.querySelector("#progbar > i").style.width = pct + "%";
    document.getElementById("proglbl").textContent = doneCount + " / " + total + " study days done (" + pct + "%)";
  }

  function render(slug) {
    var v = BY[slug];
    var main = document.getElementById("content-inner");
    if (!v) { renderHome(); return; }

    var card = el("div", "view");
    if (v.type === "day" || v.type === "gauntlet") card.appendChild(dayBar(v));
    var body = el("div", "viewbody");
    body.innerHTML = v.html;
    wrapTables(body);
    linkify(body);
    fillDateSpans(body);
    card.appendChild(body);

    main.innerHTML = "";
    main.appendChild(card);
    if (["start", "part", "day", "gauntlet"].indexOf(v.type) >= 0) main.appendChild(pager(slug));

    document.querySelectorAll("a.navlink,a.navday").forEach(function (a) {
      var on = a.dataset.slug === slug; a.classList.toggle("active", on);
      if (on) { var grp = a.closest(".navgroup"); if (grp) grp.classList.remove("collapsed"); }
    });
    document.title = txt(v.title) + " — The 80/20 Hebrew Method";
    document.getElementById("topTitle").textContent = txt(v.title);
    window.scrollTo(0, 0);
    document.body.classList.remove("nav-open");
  }

  function dayBar(v) {
    var bar = el("div", "daybar");
    var n = v.day;
    var chip = el("span", "datechip");
    if (getStart()) {
      var d = (n === 90) ? dateForGauntlet() : dateForDay(n);
      var diff = dayDiff(d);
      var rel = diff === 0 ? "Today" : diff > 0 ? "in " + diff + " day" + (diff === 1 ? "" : "s")
              : (-diff) + " day" + (diff === -1 ? "" : "s") + " ago";
      chip.textContent = fmtLong(d) + "  ·  " + rel;
      if (diff === 0) chip.classList.add("today");
      else if (diff > 0 && diff <= 3) chip.classList.add("soon");
    } else {
      chip.textContent = "Set a start date to schedule this day →";
      chip.style.cursor = "pointer";
      chip.addEventListener("click", function () { document.getElementById("startInput").focus(); });
    }
    bar.appendChild(chip);

    if (n <= 78) {
      var done = getDone();
      var btn = el("button", "completebtn" + (done[n] ? " done" : ""), "<span class='bx'></span>" + (done[n] ? "Completed" : "Mark complete"));
      btn.addEventListener("click", function () {
        var dd = getDone(); dd[n] = !dd[n]; if (!dd[n]) delete dd[n]; setDone(dd);
        btn.classList.toggle("done", !!dd[n]);
        btn.innerHTML = "<span class='bx'></span>" + (dd[n] ? "Completed" : "Mark complete");
        refreshNav();
      });
      bar.appendChild(btn);
    }
    return bar;
  }

  function fillDateSpans(root) {
    if (!getStart()) return;
    root.querySelectorAll(".daydate").forEach(function (s) {
      var n = +s.dataset.day;
      var isG = s.dataset.gauntlet || n === 90;
      var d = isG ? dateForGauntlet() : dateForDay(n);
      if (!d) return;
      s.textContent = isG ? fmtLong(d) : (fmtLong(d) + " · Study day " + n + " of 78");
    });
  }

  var APX = { A: "appA", B: "appB", C: "appC", D: "appD", E: "appE", F: "appF", G: "appG" };
  function linkify(root) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var nodes = [], nd;
    while ((nd = walker.nextNode())) {
      if (nd.parentNode && (nd.parentNode.tagName === "A" || nd.parentNode.classList.contains("he"))) continue;
      if (/Appendix\s+[A-G]\b/.test(nd.nodeValue)) nodes.push(nd);
    }
    nodes.forEach(function (n) {
      var frag = document.createDocumentFragment();
      var s = n.nodeValue, re = /Appendix\s+([A-G])\b/g, last = 0, m;
      while ((m = re.exec(s))) {
        if (m.index > last) frag.appendChild(document.createTextNode(s.slice(last, m.index)));
        var a = document.createElement("a");
        a.className = "xref"; a.href = "#" + APX[m[1]]; a.textContent = m[0];
        frag.appendChild(a); last = m.index + m[0].length;
      }
      if (last < s.length) frag.appendChild(document.createTextNode(s.slice(last)));
      n.parentNode.replaceChild(frag, n);
    });
  }

  function wrapTables(root) {
    root.querySelectorAll("table.ref, table.vocab").forEach(function (t) {
      if (t.parentNode.classList.contains("tablewrap")) return;
      var w = el("div", "tablewrap"); t.parentNode.insertBefore(w, t); w.appendChild(t);
    });
  }

  function pager(slug) {
    var i = SEQ.indexOf(slug);
    var p = el("div", "pager");
    p.appendChild(pagerLink(SEQ[i - 1], "prev", "Previous"));
    p.appendChild(pagerLink(SEQ[i + 1], "next", "Next"));
    return p;
  }
  function pagerLink(slug, cls, kick) {
    var a = el("a", cls + (slug ? "" : " disabled"));
    if (slug) { a.href = "#" + slug; a.innerHTML = "<span class='k'>" + kick + "</span><span class='v'>" + esc(txt(BY[slug].title)) + "</span>"; }
    else { a.innerHTML = "<span class='k'>" + kick + "</span><span class='v'>—</span>"; }
    return a;
  }

  function whichDayToday() {
    if (!getStart()) return null;
    var t = today();
    for (var n = 1; n <= 78; n++) { var d = dateForDay(n); if (d && midnight(d).getTime() === t.getTime()) return n; }
    var g = dateForGauntlet(); if (g && midnight(g).getTime() === t.getTime()) return 90;
    return null;
  }
  function nextUpcomingDay() {
    if (!getStart()) return 1;
    var t = today();
    for (var n = 1; n <= 78; n++) { var d = dateForDay(n); if (d && midnight(d) >= t) return n; }
    return 78;
  }

  function renderHome() {
    var main = document.getElementById("content-inner");
    var hasStart = !!getStart();
    var todayDay = hasStart ? whichDayToday() : null;
    var cards = [
      { k: "Start here", t: "How to Use This Book", d: "The method, the daily rhythm, and how to read a lesson.", s: "howto" },
      { k: "Day 0", t: "Lock In the Stakes", d: "Do this before Day 1: book the gauntlet, set the escrow.", s: "stakes" },
      { k: "Begin", t: "Day 1", d: "The three killer sounds and the survival ten.", s: "day1" },
      { k: "Reference", t: "Pronunciation & Aleph-Bet", d: "The transliteration key and how the sounds work.", s: "appC" },
      { k: "Reference", t: "The Core 400", d: "Every word in the course, week-tagged.", s: "appA" },
      { k: "Reference", t: "Verb Tables", d: "Present-tense engine, all four forms.", s: "appB" }
    ];
    var html = "<div class='hero'><div class='kick'>Hebrew in 90 Days · From Zero to a Live Conversation</div>" +
      "<h1>The 80/20 Hebrew Method</h1>" +
      "<div class='sub'>The complete day-by-day program — every session scripted, start to gauntlet. Set your start date in the sidebar and each day gets its own date.</div>" +
      "<div class='heb'>עברית</div></div>";
    if (hasStart && todayDay) {
      var dv = BY["day" + todayDay] || BY["gauntlet"];
      html += "<div class='callout'>📅 Based on your start date, today is <strong>Day " + todayDay + "</strong> — " +
              esc(txt(dv ? dv.subtitle || dv.title : "")) + ". <a class='xref' href='#day" + todayDay + "'>Go to today's lesson →</a></div>";
    } else if (!hasStart) {
      html += "<div class='callout'>👋 Set your <strong>start date</strong> in the sidebar (pick a Sunday) and every one of the 78 study days will be dated automatically, with Shabbat skipped.</div>";
    }
    html += "<div class='homegrid'>";
    cards.forEach(function (c) {
      html += "<a class='homecard' href='#" + c.s + "'><span class='hc-k'>" + c.k + "</span>" +
              "<span class='hc-t'>" + esc(c.t) + "</span><span class='hc-d'>" + esc(c.d) + "</span></a>";
    });
    html += "</div>";
    main.innerHTML = "<div class='view' style='padding:0;background:none;box-shadow:none'>" + html + "</div>";
    document.title = "The 80/20 Hebrew Method";
    document.getElementById("topTitle").textContent = "Home";
    document.querySelectorAll("a.navlink,a.navday").forEach(function (a) { a.classList.remove("active"); });
  }

  function route() {
    var slug = location.hash.replace(/^#/, "");
    if (!slug || slug === "home") { renderHome(); return; }
    render(slug);
  }

  function initStartUI() {
    var input = document.getElementById("startInput");
    var hint = document.getElementById("startHint");
    input.value = getStart();
    function upd() {
      var v = input.value;
      setStart(v);
      if (v) {
        var d = parseISO(v);
        hint.innerHTML = (d.getDay() === 0)
          ? "Study runs Sun–Fri; Shabbat is skipped automatically."
          : "⚠ That's a " + d.toLocaleDateString(undefined, { weekday: "long" }) + ". The plan assumes a <strong>Sunday</strong> start — dates still compute, but weekdays won't line up.";
      } else { hint.textContent = "Pick the Sunday you'll begin. Each day then shows its real date."; }
      refreshNav();
      route();
    }
    input.addEventListener("change", upd);
    upd();

    document.getElementById("todayBtn").addEventListener("click", function () {
      if (!getStart()) { input.focus(); return; }
      location.hash = "#day" + (whichDayToday() || nextUpcomingDay());
    });
  }

  function initSearch() {
    var box = document.getElementById("searchBox");
    box.addEventListener("input", function () {
      var q = box.value.trim().toLowerCase();
      document.querySelectorAll("a.navlink,a.navday").forEach(function (a) {
        var v = BY[a.dataset.slug];
        var hay = (a.textContent + " " + (v ? (v.title + " " + (v.subtitle || "")) : "")).toLowerCase();
        a.style.display = (!q || hay.indexOf(q) >= 0) ? "" : "none";
      });
      if (q) document.querySelectorAll(".navgroup").forEach(function (g) { g.classList.remove("collapsed"); });
      document.querySelectorAll(".wklabel").forEach(function (w) { w.style.display = q ? "none" : ""; });
    });
  }

  function initMobile() {
    document.getElementById("burger").addEventListener("click", function () { document.body.classList.toggle("nav-open"); });
    document.getElementById("scrim").addEventListener("click", function () { document.body.classList.remove("nav-open"); });
  }

  buildSidebar();
  initStartUI();
  initSearch();
  initMobile();
  refreshNav();
  window.addEventListener("hashchange", route);
  route();
})();
