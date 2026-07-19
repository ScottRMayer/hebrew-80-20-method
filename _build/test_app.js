const fs = require("fs");
const { JSDOM } = require("jsdom");

const html = fs.readFileSync(__dirname + "/app.html", "utf8");
const errors = [];
const dom = new JSDOM(html, {
  runScripts: "dangerously",
  pretendToBeVisual: true,
  url: "https://local/app.html",
  beforeParse(win) {
    win.addEventListener("error", e => errors.push("window error: " + e.message));
  }
});
const { window } = dom;
const doc = window.document;
const console2 = (...a) => process.stdout.write(a.join(" ") + "\n");

function go(hash) {
  window.location.hash = hash;
  window.dispatchEvent(new window.Event("hashchange"));
}
function setStart(v) {
  const inp = doc.getElementById("startInput");
  inp.value = v;
  inp.dispatchEvent(new window.Event("change"));
}

setTimeout(() => {
  try {
    // sidebar built?
    const navdays = doc.querySelectorAll("a.navday").length;
    console2("nav day links:", navdays, navdays === 79 ? "OK" : "EXPECTED 79");

    // set start date (Sunday Jul 5 2026)
    setStart("2026-07-05");

    // nav dates populated?
    const d1 = doc.querySelector('a.navday[data-day="1"] .nd-date').textContent;
    const d7 = doc.querySelector('a.navday[data-day="7"] .nd-date').textContent;
    console2("Day1 nav date:", d1);
    console2("Day7 nav date:", d7);

    // render a normal day
    go("#day13");
    const dh = doc.querySelector("#content-inner .day-focus");
    const chip = doc.querySelector("#content-inner .datechip");
    const daydate = doc.querySelector("#content-inner .daydate");
    console2("Day13 focus:", dh ? dh.textContent.slice(0, 40) : "MISSING");
    console2("Day13 chip:", chip ? chip.textContent.slice(0, 60) : "MISSING");
    console2("Day13 dmeta datedspan:", daydate ? daydate.textContent : "MISSING");
    console2("Day13 has pager:", !!doc.querySelector("#content-inner .pager"));

    // appendix linkify inside a day?
    const xref = doc.querySelector("#content-inner a.xref");
    console2("Day13 appendix auto-link:", xref ? (xref.textContent + " -> " + xref.getAttribute("href")) : "none-on-this-day");

    // complete toggle
    const btn = doc.querySelector("#content-inner .completebtn");
    if (btn) { btn.dispatchEvent(new window.Event("click")); }
    console2("progress label after 1 complete:", doc.getElementById("proglbl").textContent);

    // render gauntlet + check its date != day78
    go("#gauntlet");
    const gchip = doc.querySelector("#content-inner .datechip");
    console2("Gauntlet chip:", gchip ? gchip.textContent.slice(0, 50) : "MISSING");
    go("#day78");
    const d78chip = doc.querySelector("#content-inner .datechip");
    console2("Day78 chip:", d78chip ? d78chip.textContent.slice(0, 50) : "MISSING");

    // render a reference (pronunciation) and worksheets
    go("#appC");
    console2("appC title h2:", (doc.querySelector("#content-inner h2") || {}).textContent);
    go("#appA");
    const heb = doc.querySelector("#content-inner .he");
    console2("appA has Hebrew glyph:", heb ? heb.textContent : "MISSING");

    // home
    go("#home");
    console2("home hero present:", !!doc.querySelector("#content-inner .hero"));

    console2("JS runtime errors:", errors.length ? errors.join(" | ") : "NONE");
    console2("RESULT: all views navigable without throwing");
  } catch (e) {
    console2("TEST EXCEPTION:", e.message, "\n", e.stack);
  }
}, 300);
