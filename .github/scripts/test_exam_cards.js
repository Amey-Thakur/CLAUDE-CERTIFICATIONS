/* Prove the two card renderers execute without throwing, and that each one
 * paints the disclaimer the image has to carry. A canvas stub records every
 * string drawn so the text can be asserted. */
const fs = require("fs");
const vm = require("vm");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const SRC = fs.readFileSync(path.join(ROOT, ".github/pages/js/exam.js"), "utf8");
const BANK = JSON.parse(fs.readFileSync(path.join(ROOT, "question-bank.json"), "utf8"));

const painted = [];
function ctx2d() {
  return {
    fillStyle: "", strokeStyle: "", lineWidth: 1, lineCap: "", font: "", textAlign: "",
    fillRect() {}, strokeRect() {}, beginPath() {}, closePath() {}, moveTo() {},
    lineTo() {}, arcTo() {}, stroke() {}, fill() {}, save() {}, restore() {},
    fillText(t) { painted.push(String(t)); },
    measureText(t) { return { width: String(t).length * 9 }; }
  };
}

const store = {};
function makeNode(tag) {
  const n = {
    tagName: tag, className: "", id: "", type: "", value: "", maxLength: 0,
    placeholder: "", disabled: false, checked: false, selected: false, href: "",
    download: "", width: 0, height: 0, style: {}, dataset: {}, children: [], _text: "", _h: {},
    classList: { add() {}, remove() {}, toggle() {} },
    setAttribute() {}, appendChild(c) { this.children.push(c); return c; },
    addEventListener(ev, fn) { this._h[ev] = fn; }, removeEventListener() {},
    remove() {}, scrollIntoView() {},
    click() { if (this.disabled) return; if (this._h.click) this._h.click({ preventDefault() {} }); },
    dispatchEvent() {}, querySelectorAll() { return []; }, querySelector() { return null; },
    getContext: () => ctx2d(),
    toBlob(cb) { cb({ size: 1 }); },
    get textContent() { return this._text; }, set textContent(v) { this._text = String(v); },
    get innerHTML() { return ""; }, set innerHTML(v) { this.children.length = 0; }
  };
  return n;
}
const collect = (n, out = [], d = 0) => {
  if (d > 40) return out;
  out.push(n);
  (n.children || []).forEach(c => collect(c, out, d + 1));
  return out;
};
const settle = async (n = 30) => { for (let i = 0; i < n; i++) await Promise.resolve(); };

const mount = makeNode("div");
mount.id = "exam-app";
const docEl = makeNode("html");
docEl.requestFullscreen = () => Promise.resolve();
const document = {
  body: makeNode("body"), documentElement: docEl, fullscreenElement: docEl, hidden: false,
  getElementById: id => (id === "exam-app" ? mount : null),
  createElement: makeNode, addEventListener() {}, removeEventListener() {},
  querySelectorAll: () => [], querySelector: () => null, exitFullscreen: () => Promise.resolve()
};
const ctx = {
  document, console, navigator: {}, location: { search: "?exam=developer-professional" },
  localStorage: { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = v; }, removeItem: k => { delete store[k]; } },
  performance: { now: () => 0 },
  setInterval: () => 1, clearInterval() {}, setTimeout: () => 0,
  fetch: () => Promise.resolve({ json: () => Promise.resolve(BANK) }),
  Promise, Math, JSON, Object, Array, String, Number, Error, Date,
  URL: { createObjectURL: () => "blob:x", revokeObjectURL() {} }
};
ctx.window = { addEventListener() {}, removeEventListener() {}, confirm: () => true, alert() {}, scrollTo() {}, document };
ctx.globalThis = ctx;
vm.createContext(ctx);
vm.runInContext(SRC, ctx);

const tickAll = nodes => nodes.filter(n => n.type === "checkbox" && !n.checked)
  .forEach(b => { b.checked = true; if (b._h.change) b._h.change({}); });

const named = t => collect(mount).find(n => n.tagName === "button" && n._text === t);
let fails = 0;
const check = (name, cond, d) => { console.log(`  ${cond ? "ok  " : "FAIL"}  ${name}${cond || !d ? "" : " -- " + d}`); if (!cond) fails++; };

(async () => {
  await settle();
  collect(mount).filter(n => n.type === "checkbox").forEach(b => { b.checked = true; if (b._h.change) b._h.change({}); });
  const nameBox = collect(mount).find(n => n.id === "exam-name");
  if (nameBox) nameBox.value = "Amey Thakur";
  check("the deep link preselected Developer Professional",
        collect(mount).some(n => n._text === "CCDV-P"));
  named("Check in").click();
  await settle();
  tickAll(collect(mount));
  named("I accept. Start the exam").click();
  await settle();
  // Answer the first item, then finish via review.
  const opt = collect(mount).find(n => (n.className || "").indexOf("exam__option") !== -1);
  if (opt) opt.click();
  await settle();
  named("Review all").click();
  await settle();
  named("Submit the exam").click();
  await settle();

  painted.length = 0;
  const full = named("Download the score report");
  check("the score report button exists", !!full);
  full.click();
  const reportText = painted.join(" ");
  check("the score report renders text", painted.length > 20, `${painted.length} strings`);
  check("it names the candidate", /Amey Thakur/.test(reportText));
  check("it carries the repository", /amey-thakur\.github\.io/.test(reportText));
  check("it says it is not a credential", /Not an official credential/i.test(reportText));

  painted.length = 0;
  const social = named("Download a card to share");
  check("the share card button exists", !!social);
  social.click();
  const socialText = painted.join(" ");
  check("the share card renders text", painted.length > 5, `${painted.length} strings`);
  check("it is labeled a practice result", /PRACTICE RESULT/.test(socialText));
  check("it carries the disclaimer too", /not a credential/i.test(socialText));
  check("it carries the repository", /amey-thakur\.github\.io/.test(socialText));

  console.log(fails ? `\n${fails} failure(s)` : "\nall card checks passed");
  process.exit(fails ? 1 : 0);
})();
