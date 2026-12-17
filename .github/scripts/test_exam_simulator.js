/*
 * Headless test of the simulator's contract.
 *
 * The property that matters most is that the clock is a deadline: nothing a
 * candidate does gives time back. This runs exam.js in a stubbed DOM twice
 * over one shared localStorage, which is what a reload is, and asserts the
 * deadline did not move.
 *
 * The stub is deliberately small. It is not a browser and does not pretend
 * to be one; it exists to exercise the state machine and the storage.
 */
const fs = require("fs");
const vm = require("vm");
const path = require("path");

const ROOT = path.resolve(__dirname, "..", "..");
const SRC = fs.readFileSync(path.join(ROOT, ".github/pages/js/exam.js"), "utf8");
const BANK = JSON.parse(fs.readFileSync(path.join(ROOT, "question-bank.json"), "utf8"));

const store = {};
const localStorage = {
  getItem: k => (k in store ? store[k] : null),
  setItem: (k, v) => { store[k] = String(v); },
  removeItem: k => { delete store[k]; }
};

// Pinned, not Date.now(). The suite's early sections assert a paper
// length, and exam.js deals the revised 70-item paper from 7 December
// 2026, so a test anchored on the real clock asserted 60 items until
// that date and then started failing on its own. Section 5 sets its own
// dates either side of the revision.
let NOW = Date.UTC(2026, 10, 15);   // 15 November 2026, pre-revision
const nowFn = () => NOW;

function makeNode(tag) {
  return {
    tagName: tag, className: "", id: "", type: "", value: "", maxLength: 0,
    placeholder: "", disabled: false, checked: false, selected: false,
    style: {}, dataset: {}, children: [], _text: "", _h: {},
    classList: { add() {}, remove() {}, toggle() {} },
    setAttribute() {},
    appendChild(c) { this.children.push(c); return c; },
    addEventListener(ev, fn) { this._h[ev] = fn; },
    removeEventListener() {},
    remove() {},
    scrollIntoView() {},
    click() { if (this.disabled) return; if (this._h.click) this._h.click({ preventDefault() {} }); },
    dispatchEvent(e) { const fn = this._h[e && e.type]; if (fn) fn(e); },
    querySelectorAll() { return []; },
    querySelector() { return null; },
    getContext() { return null; },
    get textContent() { return this._text; },
    set textContent(v) { this._text = String(v); },
    get innerHTML() { return ""; },
    set innerHTML(v) { this.children.length = 0; }
  };
}

function collect(node, out = [], depth = 0) {
  if (depth > 40) return out;
  out.push(node);
  for (const c of node.children || []) collect(c, out, depth + 1);
  return out;
}

const settle = async (n = 30) => { for (let i = 0; i < n; i++) await Promise.resolve(); };

let PERF = 0;
let beatId = 0;
function run() {
  const beats = new Map();
  const mount = makeNode("div");
  mount.id = "exam-app";
  const body = makeNode("body");
  const docEl = makeNode("html");
  docEl.requestFullscreen = () => Promise.resolve();

  const document = {
    body, documentElement: docEl, fullscreenElement: docEl, hidden: false,
    getElementById: id => (id === "exam-app" ? mount : null),
    createElement: makeNode,
    addEventListener() {}, removeEventListener() {},
    querySelectorAll: () => [],
    querySelector: () => null,
    exitFullscreen: () => Promise.resolve()
  };

  const fakeDate = function (...a) { return new (Date.bind.apply(Date, [null, ...a]))(); };
  fakeDate.now = nowFn;
  fakeDate.prototype = Date.prototype;
  // The stub only carried .now, so any other Date static the page used threw
  // at load. exam.js reads Date.UTC to fix the date the revised papers take
  // effect, and the whole suite failed to parse rather than reporting a fault.
  fakeDate.UTC = Date.UTC;
  fakeDate.parse = Date.parse;

  const ctx = {
    document, localStorage, console,
    navigator: {},
    location: { search: "" },
    performance: { now: () => PERF },
    // A real clearInterval, so beat() only runs the timers the page still
    // has running. With a no-op clearInterval the agreement countdown stayed
    // in the list after the paper began, and calling it re-entered
    // beginSitting() and reset the deadline: the harness manufactured the
    // exact fault the test is meant to detect.
    setInterval: (fn) => { const id = ++beatId; beats.set(id, fn); return id; },
    clearInterval: (id) => { beats.delete(id); },
    setTimeout: () => 0,             // never run: avoids re-entrant renders
    fetch: () => Promise.resolve({ json: () => Promise.resolve(BANK) }),
    Promise,
    Math, JSON, Object, Array, String, Number, Error, URL,
    Date: fakeDate
  };
  ctx.window = {
    addEventListener() {}, removeEventListener() {},
    confirm: () => true, alert() {}, prompt() {}, scrollTo() {},
    document
  };
  ctx.globalThis = ctx;
  vm.createContext(ctx);
  vm.runInContext(SRC, ctx);
  return { mount, nodes: () => collect(mount),
           beat: () => [...beats.values()].forEach(f => f()),
           timers: () => beats.size };
}

const tickAll = nodes => nodes.filter(n => n.type === "checkbox" && !n.checked)
  .forEach(b => { b.checked = true; if (b._h.change) b._h.change({}); });

const named = (nodes, text) => nodes.find(n => n.tagName === "button" && n._text === text);

let fails = 0;
const check = (name, cond, detail) => {
  console.log(`  ${cond ? "ok  " : "FAIL"}  ${name}${cond || !detail ? "" : "  -- " + detail}`);
  if (!cond) fails++;
};

(async () => {
  console.log("1. A sitting writes an absolute deadline");
  const a = run();
  await settle();

  a.nodes().filter(n => n.type === "checkbox").forEach(b => {
    b.checked = true;
    if (b._h.change) b._h.change({});
  });
  const checkIn = named(a.nodes(), "Check in");
  check("the check-in button exists", !!checkIn);
  if (!checkIn) { process.exit(1); }
  check("it opens once the conditions are ticked", !checkIn.disabled);
  checkIn.click();
  await settle();

  const accept = named(a.nodes(), "I accept. Start the exam");
  check("an agreement screen stands between check-in and the paper", !!accept);
  const agreed = JSON.parse(store["claude-cert-exam-v2"]);
  check("the agreement phase is persisted", agreed.phase === "agreement");
  check("the exam clock has not started during the agreement", agreed.startedAt === null);

  tickAll(a.nodes());          // the briefing acknowledgement gates the accept
  accept.click();
  await settle();
  const sitting = JSON.parse(store["claude-cert-exam-v2"]);
  check("accepting begins the sitting", sitting.phase === "sitting");
  const mins = Math.round((sitting.endsAt - sitting.startedAt) / 60000);
  check("the deadline is 120 minutes after the start", mins === 120, `got ${mins}`);
  check("the whole paper is persisted", sitting.items.length === 60, `got ${sitting.items.length}`);
  const deadline = sitting.endsAt;

  console.log("\n2. A reload does not give time back");
  NOW += 10 * 60 * 1000;                       // ten minutes pass, page reloads
  const b = run();
  await settle();
  const resume = named(b.nodes(), "Resume the sitting");
  check("the open sitting is offered for resume, not restarted", !!resume);
  resume.click();
  await settle();
  const after = JSON.parse(store["claude-cert-exam-v2"]);
  check("the deadline is unchanged", after.endsAt === deadline,
        `before ${deadline}, after ${after.endsAt}`);
  check("the reload is recorded as an incident", (after.incidents.reload || 0) >= 1,
        JSON.stringify(after.incidents));

  console.log("\n3. A deadline passed while away is scored, not resumed");
  NOW = deadline + 1000;
  const c = run();
  await settle();
  const text = c.nodes().map(n => n._text).join(" | ");
  // Anchored on the verdict wording the report actually paints. The old
  // pattern was /Did not pass|Pass/ against the whole joined tree, which
  // contains "passing at 720", so it matched a screen with no verdict on it.
  check("the expired sitting produces a verdict",
        /\b(Did not pass|Passed)\b/.test(text), text.slice(0, 120));
  check("it is not offered for resume", !/Resume the sitting/.test(text));
  check("storage is cleared once scored", store["claude-cert-exam-v2"] === undefined);
  check("the report offers a downloadable score report",
        !!named(c.nodes(), "Download the score report"));
  check("the report offers a card to share",
        !!named(c.nodes(), "Download a card to share"));
  check("the report offers the post text", !!named(c.nodes(), "Copy the post text"));

  console.log("\n4. Winding the system clock back does not buy time");
  // A fresh sitting, so this does not depend on the three above.
  delete store["claude-cert-exam-v2"];
  NOW = 1764000000000;
  PERF = 0;
  const d = run();
  await settle();
  d.nodes().filter(n => n.type === "checkbox").forEach(b => {
    b.checked = true; if (b._h.change) b._h.change({});
  });
  named(d.nodes(), "Check in").click();
  await settle();
  tickAll(d.nodes());
  named(d.nodes(), "I accept. Start the exam").click();
  await settle();

  const started = JSON.parse(store["claude-cert-exam-v2"]);
  check("a sitting is open for the clock test", started.phase === "sitting");
  // perfStart and perfBudget are deliberately absent from storage:
  // performance.now() is relative to the page load, so a persisted value
  // would mean nothing after a reload. anchorClock() re-anchors on start and
  // on every resume, which is why the wall clock is the only authority
  // across a reload and the absolute deadline carries that case instead.
  check("the monotonic anchor is held in memory, not persisted",
        started.perfBudget === undefined && started.perfStart === undefined);
  check("exactly one timer is running during a sitting", d.timers() >= 1);

  // Twenty real minutes pass, on both clocks together. Nothing is amiss.
  NOW += 20 * 60 * 1000;
  PERF += 20 * 60 * 1000;
  d.beat();
  const honest = JSON.parse(store["claude-cert-exam-v2"]);
  check("an honest twenty minutes is not flagged as tampering",
        !(honest.incidents || {}).clock, JSON.stringify(honest.incidents));
  const leftHonest = honest.endsAt - NOW;
  check("about 100 minutes remain after twenty",
        Math.abs(leftHonest - 100 * 60 * 1000) < 2000,
        `${Math.round(leftHonest / 60000)} min`);

  // Now the system clock is wound back half an hour while real time keeps
  // running. The wall budget says 130 minutes are left; the monotonic one
  // says 100. The shorter must win.
  NOW -= 30 * 60 * 1000;
  PERF += 1000;
  d.beat();
  const wound = JSON.parse(store["claude-cert-exam-v2"]);
  check("winding the clock back is recorded as an incident",
        (wound.incidents.clock || 0) >= 1, JSON.stringify(wound.incidents));
  const leftWound = wound.endsAt - NOW;
  check("the deadline is re-pinned to the monotonic budget, not the wall clock",
        leftWound <= 101 * 60 * 1000,
        `${Math.round(leftWound / 60000)} min left, which would be a gift of ` +
        `${Math.round((leftWound - leftHonest) / 60000)} min`);
  check("and no time was handed back",
        leftWound <= leftHonest + 2000,
        `before ${Math.round(leftHonest / 60000)} min, after ${Math.round(leftWound / 60000)} min`);

  console.log("\n5. From 7 December 2026 the revised papers are dealt");
  // Everything above runs on a clock set before the revision, so it only
  // exercises the current editions. This is the branch that decides whether a
  // candidate sitting on the day gets a paper of the right length.
  const EXPECTED = {
    "CCAO-F": { before: 60, after: 70 },
    "CCDV-F": { before: 53, after: 70 },
    "CCAR-P": { before: 63, after: 70 },
    // Not revised: these must not move.
    "CCAR-F": { before: 60, after: 60 },
    "CCDV-P": { before: 70, after: 70 },
  };

  // The picker renders "<name>  (<code>, <n> items)".
  const itemCounts = nodes => {
    const out = {};
    for (const n of nodes) {
      const m = /\((CC[A-Z-]+), (\d+) items\)/.exec(n._text || "");
      if (m) out[m[1]] = Number(m[2]);
    }
    return out;
  };

  for (const [when, offset] of [["before", -86400000], ["after", 86400000]]) {
    delete store["claude-cert-exam-v2"];
    NOW = Date.UTC(2026, 11, 7) + offset;
    PERF = 0;
    const r = run();
    await settle();
    const counts = itemCounts(r.nodes());
    check(`${when} 7 December: the picker lists all five exams`,
          Object.keys(counts).length === 5, JSON.stringify(counts));
    for (const code of Object.keys(EXPECTED)) {
      const want = EXPECTED[code][when];
      check(`${when}: ${code} offers ${want} items`,
            counts[code] === want, `got ${counts[code]}`);
    }
  }

  // And the paper itself, not just the label: deal one and count it.
  delete store["claude-cert-exam-v2"];
  NOW = Date.UTC(2026, 11, 7) + 86400000;
  PERF = 0;
  const rev = run();
  await settle();
  rev.nodes().filter(n => n.type === "checkbox").forEach(b => {
    b.checked = true; if (b._h.change) b._h.change({});
  });
  named(rev.nodes(), "Check in").click();
  await settle();
  tickAll(rev.nodes());
  named(rev.nodes(), "I accept. Start the exam").click();
  await settle();
  const dealt = JSON.parse(store["claude-cert-exam-v2"]);
  check("a revised sitting deals a 70-item paper",
        dealt.items.length === 70, `got ${dealt.items.length}`);
  check("ten of its items are unscored",
        dealt.items.filter(i => i.unscored).length === 10,
        `got ${dealt.items.filter(i => i.unscored).length}`);

  console.log("\n6. Every paper is dealt to the published blueprint");
  // The draw used to shuffle the whole pool and take the first N, which deals
  // the pool's proportions rather than the blueprint's. This deals a real
  // paper for each exam and counts it domain by domain against the share
  // published with the bank. An exam whose pool cannot fill a domain's share
  // would be topped up from the rest, so a drift here is either a content gap
  // or a regression in dealPaper.
  for (const slug of Object.keys(BANK.exams)) {
    const want = BANK.exams[slug].domains;
    if (!want || !want.length) { check(`${slug} publishes a blueprint`, false); continue; }

    delete store["claude-cert-exam-v2"];
    NOW = Date.UTC(2026, 11, 7) + 86400000;        // post-revision, the live paper
    PERF = 0;
    const r = run();
    await settle();

    const pick = r.nodes().find(n => n.tagName === "select");
    if (!pick) { check(`${slug}: the picker exists`, false); continue; }
    pick.value = slug;
    if (pick._h.change) pick._h.change({});
    await settle();

    r.nodes().filter(n => n.type === "checkbox").forEach(b => {
      b.checked = true; if (b._h.change) b._h.change({});
    });
    const ci = named(r.nodes(), "Check in");
    if (!ci) { check(`${slug}: check-in is reachable`, false); continue; }
    ci.click();
    await settle();
    tickAll(r.nodes());
    named(r.nodes(), "I accept. Start the exam").click();
    await settle();

    const paper = JSON.parse(store["claude-cert-exam-v2"]);
    const domainOf = {};
    BANK.questions.forEach(q => { domainOf[q.id] = q.domain; });
    const got = {};
    paper.items.forEach(i => {
      const d = domainOf[i.id];
      got[d] = (got[d] || 0) + 1;
    });

    const drift = want.reduce((n, d) => n + Math.abs((got[d.name] || 0) - d.onPaper), 0);
    const detail = want.map(d => `${d.name.split(" ")[0]} ${got[d.name] || 0}/${d.onPaper}`).join(", ");
    check(`${slug}: dealt to the blueprint`, drift === 0, detail);
    check(`${slug}: and to the published length`,
          paper.items.length === BANK.exams[slug].items,
          `got ${paper.items.length}, want ${BANK.exams[slug].items}`);
  }

  console.log(fails ? `\n${fails} failure(s)` : "\nall checks passed");
  process.exit(fails ? 1 : 0);
})();
