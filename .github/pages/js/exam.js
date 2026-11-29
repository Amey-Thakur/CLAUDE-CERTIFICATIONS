/*
 * A full-length exam simulator, run under exam conditions.
 *
 * The practice engine on guide/quiz.md is a drill. This is a sitting, and it
 * is deliberately unforgiving, because the thing it teaches is what two hours
 * of sustained attention against a clock feels like, and a simulator you can
 * pause teaches the opposite.
 *
 * The sequence follows the real delivery rather than a quiz:
 *
 *   setup  ->  agreement  ->  sitting  ->  review  ->  score report
 *
 * Seat time is modeled too. The real appointment is about 135 minutes for
 * 120 minutes of testing, because the agreement and the survey sit outside
 * the exam clock. Here the agreement has its own five-minute budget and the
 * 120 minutes do not begin until it is accepted.
 *
 * What is enforced while a sitting is live:
 *
 *   - the clock is an absolute deadline, written to storage. Reloading the
 *     page, closing the tab, or reopening it later does not give a second
 *     back. The sitting resumes where it was, with the time that actually
 *     elapsed already gone
 *   - full screen is required, not offered. Leaving it blocks the paper
 *     behind an overlay and is recorded. The clock keeps running behind it
 *   - leaving the window or hiding the tab is recorded
 *   - copy, cut, paste, context menu, print, save, find, view source and
 *     the usual developer shortcuts are intercepted and recorded
 *   - every incident is counted by kind and printed on the score report
 *
 * What it cannot do, and does not pretend to: there is no camera, no
 * microphone, and nothing is transmitted anywhere. It cannot see your desk,
 * your phone, or a second machine. The question bank is a public JSON file
 * in this repository, so a determined reader can simply open it. None of
 * that is a loophole this page can close, and a score you got around it is
 * a score about nothing. The enforcement here exists to make accidental
 * cheating hard and deliberate cheating conscious.
 *
 * This is not an Anthropic product and not a Pearson VUE delivery.
 */
(function () {
  var mount = document.getElementById("exam-app");
  if (!mount) return;

  var LETTERS = ["A", "B", "C", "D", "E", "F"];
  var KEY = "claude-cert-exam-v2", NAME_KEY = "claude-cert-exam-name";

  /* Read from the mirrored exam guides. */
  var EXAMS = {
    "associate-foundations":  { code: "CCAO-F", name: "Claude Certified Associate, Foundations",  items: 60, scored: 60, minutes: 120 },
    "developer-foundations":  { code: "CCDV-F", name: "Claude Certified Developer, Foundations",  items: 53, scored: 53, minutes: 120 },
    "developer-professional": { code: "CCDV-P", name: "Claude Certified Developer, Professional", items: 70, scored: 60, minutes: 120 },
    "architect-foundations":  { code: "CCAR-F", name: "Claude Certified Architect, Foundations",  items: 60, scored: 60, minutes: 120 },
    "architect-professional": { code: "CCAR-P", name: "Claude Certified Architect, Professional", items: 63, scored: 63, minutes: 120 }
  };
  var PASS = 720, SCALE_LO = 100, SCALE_HI = 1000, AGREE_SECONDS = 300;

  var INCIDENT_LABEL = {
    blur: "left the exam window",
    hidden: "switched tab or minimized",
    fullscreen: "left full screen",
    reload: "reloaded or reopened the page",
    copy: "tried to copy or cut",
    paste: "tried to paste",
    context: "opened the context menu",
    print: "tried to print or save the page",
    shortcut: "used a blocked keyboard shortcut"
  };

  var BANK = null, S = null, ticker = null, locked = false;

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function shuffle(list) {
    for (var i = list.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = list[i]; list[i] = list[j]; list[j] = t;
    }
    return list;
  }
  function clock(sec) {
    if (sec < 0) sec = 0;
    var h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
    return (h ? h + ":" + ("0" + m).slice(-2) : String(m)) + ":" + ("0" + s).slice(-2);
  }
  function plural(n, word) { return n + " " + word + (n === 1 ? "" : "s"); }

  /* ----------------------------------------------------------- persistence */
  /* The deadline is stored as an absolute time. That is the whole trick: a
     reload cannot give time back, because nothing counts elapsed time except
     the difference between now and a moment fixed when the exam began. */

  function save() {
    if (!S) return;
    try {
      localStorage.setItem(KEY, JSON.stringify({
        slug: S.slug, phase: S.phase, endsAt: S.endsAt, startedAt: S.startedAt,
        agreeEndsAt: S.agreeEndsAt, index: S.index, incidents: S.incidents,
        who: S.who,
        items: S.items.map(function (i) {
          return { id: i.q.id, order: i.order, given: i.given,
                   flagged: i.flagged, unscored: i.unscored };
        })
      }));
    } catch (err) { /* storage refused; the sitting still works in memory */ }
  }
  function clearSaved() {
    try { localStorage.removeItem(KEY); } catch (err) { /* nothing to do */ }
  }
  function loadSaved() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return null;
      var d = JSON.parse(raw);
      if (!d || !EXAMS[d.slug] || !d.items || !d.items.length) return null;
      return d;
    } catch (err) { return null; }
  }

  function rebuild(saved) {
    var byId = {};
    BANK.questions.forEach(function (q) { byId[q.id] = q; });
    var items = [];
    for (var i = 0; i < saved.items.length; i++) {
      var rec = saved.items[i], q = byId[rec.id];
      if (!q) return null;                       /* bank changed under it */
      var pairs = rec.order.map(function (k) {
        return { text: q.options[k], correct: k === q.answer };
      });
      items.push({
        q: q, order: rec.order, pairs: pairs,
        answer: pairs.findIndex(function (p) { return p.correct; }),
        given: rec.given, flagged: !!rec.flagged, unscored: !!rec.unscored
      });
    }
    return {
      slug: saved.slug, exam: EXAMS[saved.slug], items: items,
      index: saved.index || 0, phase: saved.phase,
      endsAt: saved.endsAt, startedAt: saved.startedAt,
      agreeEndsAt: saved.agreeEndsAt,
      incidents: saved.incidents || {}, submitted: false, who: saved.who || ""
    };
  }

  function note(kind) {
    if (!S || S.submitted) return;
    S.incidents[kind] = (S.incidents[kind] || 0) + 1;
    save();
  }
  function incidentTotal() {
    return Object.keys(S.incidents).reduce(function (n, k) { return n + S.incidents[k]; }, 0);
  }

  /* -------------------------------------------------------------- lockdown */

  function onBlur()  { note("blur"); }
  function onHide()  { if (document.hidden) note("hidden"); }
  function onCopy(e) { e.preventDefault(); note("copy"); }
  function onPaste(e) { e.preventDefault(); note("paste"); }
  function onContext(e) { e.preventDefault(); note("context"); }
  function onBeforePrint() { note("print"); }
  function onLeave(e) {
    if (S && !S.submitted) { e.preventDefault(); e.returnValue = ""; return ""; }
  }
  function onKey(e) {
    var k = (e.key || "").toLowerCase();
    var mod = e.ctrlKey || e.metaKey;
    var blocked =
      (mod && ["c", "x", "v", "p", "s", "f", "u", "a"].indexOf(k) !== -1) ||
      (mod && e.shiftKey && ["i", "j", "c"].indexOf(k) !== -1) ||
      k === "f12";
    if (blocked) { e.preventDefault(); note("shortcut"); return; }
    /* Keyboard navigation, which the real interface also offers. */
    if (S && S.phase === "sitting") {
      var n = LETTERS.indexOf((e.key || "").toUpperCase());
      var opts = document.querySelectorAll(".exam__option");
      if (n >= 0 && n < opts.length) { opts[n].click(); return; }
      if (k === "arrowright" && S.index < S.items.length - 1) { S.index++; save(); renderItem(); }
      if (k === "arrowleft" && S.index > 0) { S.index--; save(); renderItem(); }
    }
  }
  function onFullscreenChange() {
    if (!S || S.submitted || !locked) return;
    if (!document.fullscreenElement) { note("fullscreen"); paintGate(); }
    else { paintGate(); }
  }

  function lock() {
    if (locked) return;
    locked = true;
    window.addEventListener("blur", onBlur);
    document.addEventListener("visibilitychange", onHide);
    document.addEventListener("copy", onCopy);
    document.addEventListener("cut", onCopy);
    document.addEventListener("paste", onPaste);
    document.addEventListener("contextmenu", onContext);
    document.addEventListener("keydown", onKey, true);
    document.addEventListener("fullscreenchange", onFullscreenChange);
    window.addEventListener("beforeprint", onBeforePrint);
    window.addEventListener("beforeunload", onLeave);
    document.body.classList.add("exam-locked");
  }
  function unlock() {
    locked = false;
    window.removeEventListener("blur", onBlur);
    document.removeEventListener("visibilitychange", onHide);
    document.removeEventListener("copy", onCopy);
    document.removeEventListener("cut", onCopy);
    document.removeEventListener("paste", onPaste);
    document.removeEventListener("contextmenu", onContext);
    document.removeEventListener("keydown", onKey, true);
    document.removeEventListener("fullscreenchange", onFullscreenChange);
    window.removeEventListener("beforeprint", onBeforePrint);
    window.removeEventListener("beforeunload", onLeave);
    document.body.classList.remove("exam-locked");
    if (document.fullscreenElement && document.exitFullscreen) {
      try { document.exitFullscreen(); } catch (err) { /* nothing to do */ }
    }
  }
  function goFullscreen() {
    var target = document.documentElement;
    if (target.requestFullscreen) {
      return target.requestFullscreen().catch(function () { /* refused */ });
    }
    return Promise.resolve();
  }

  /* The gate. Leaving full screen does not pause anything; it puts the paper
     behind a panel and lets the clock run, which is the honest penalty. */
  function paintGate() {
    var gate = document.getElementById("exam-gate");
    var need = locked && !document.fullscreenElement && S && !S.submitted;
    if (!need) { if (gate) gate.remove(); return; }
    if (gate) return;
    gate = el("div", "exam__gate");
    gate.id = "exam-gate";
    var box = el("div", "exam__gate-box");
    box.appendChild(el("p", "exam__gate-title", "Full screen is required"));
    box.appendChild(el("p", "exam__gate-text",
      "The paper is hidden because the window left full screen. This has been " +
      "recorded and appears on your score report. The clock has not stopped."));
    var back = el("button", "exam__button exam__button--primary", "Return to the exam");
    back.type = "button";
    back.addEventListener("click", function () { goFullscreen().then(paintGate); });
    box.appendChild(back);
    var quit = el("button", "exam__button", "Abandon this sitting");
    quit.type = "button";
    quit.addEventListener("click", function () {
      if (window.confirm("Abandon the sitting? It will be scored as it stands.")) submit("abandoned");
    });
    box.appendChild(quit);
    gate.appendChild(box);
    mount.appendChild(gate);
  }

  /* ------------------------------------------------------------------ boot */

  function boot() {
    var saved = loadSaved();
    if (!saved) { renderSetup(); return; }
    if (Date.now() >= saved.endsAt && saved.phase !== "agreement") {
      /* The clock ran out while the page was closed. That is a submission. */
      S = rebuild(saved);
      if (!S) { clearSaved(); renderSetup(); return; }
      note("reload");
      submit("expired");
      return;
    }
    renderResume(saved);
  }

  function renderResume(saved) {
    mount.innerHTML = "";
    var e = EXAMS[saved.slug];
    var left = Math.round((saved.endsAt - Date.now()) / 1000);
    var card = el("div", "exam__card");
    card.appendChild(el("h2", "exam__title", "A sitting is still open"));
    card.appendChild(el("p", "exam__lead",
      e.name + " (" + e.code + "). The clock has been running since you began and " +
      clock(left) + " remains of " + e.minutes + " minutes. Time spent away from " +
      "this page is gone; resuming does not return any of it."));

    var go = el("button", "exam__button exam__button--primary", "Resume the sitting");
    go.type = "button";
    go.addEventListener("click", function () {
      S = rebuild(saved);
      if (!S) { clearSaved(); renderSetup(); return; }
      note("reload");
      lock();
      goFullscreen().then(function () {
        S.phase = "sitting"; save();
        renderItem();
      });
    });
    card.appendChild(go);

    var drop = el("button", "exam__button", "Discard it and start again");
    drop.type = "button";
    drop.addEventListener("click", function () {
      if (window.confirm("Discard the open sitting? Its answers are lost and nothing is scored.")) {
        clearSaved(); S = null; renderSetup();
      }
    });
    card.appendChild(drop);
    mount.appendChild(card);
  }

  /* ----------------------------------------------------------------- setup */

  function renderSetup() {
    stopClock(); unlock();
    mount.innerHTML = "";
    var card = el("div", "exam__card");

    card.appendChild(el("h2", "exam__title", "Sit a full-length practice exam"));
    card.appendChild(el("p", "exam__lead",
      "One sitting, at the real length, under conditions that do not bend. " +
      "Read what is enforced before you choose."));

    var label = el("label", "exam__label", "Certification");
    label.setAttribute("for", "exam-pick");
    var pick = el("select", "exam__select");
    pick.id = "exam-pick";
    /* Each certification links here with its own slug, so a candidate who
       arrives from their exam folder lands on their own paper rather than
       having to find it in a list. */
    var wanted = (location.search.match(/[?&]exam=([a-z-]+)/) || [])[1];
    Object.keys(EXAMS).forEach(function (slug) {
      var e = EXAMS[slug];
      var have = BANK.questions.filter(function (q) { return q.exam === slug; }).length;
      var o = el("option", null, e.name + "  (" + e.code + ", " + e.items + " items)");
      o.value = slug;
      if (have < e.items) { o.textContent += "  — only " + have + " in the bank"; o.disabled = true; }
      if (slug === wanted && !o.disabled) o.selected = true;
      pick.appendChild(o);
    });
    /* Settle on a slug rather than trusting the control to have one. An
       empty value here used to throw inside paintFacts, and the failure
       surfaced as "the question bank could not be loaded", which pointed
       at the wrong thing entirely. */
    var usable = Object.keys(EXAMS).filter(function (slug) {
      return BANK.questions.filter(function (q) { return q.exam === slug; }).length >= EXAMS[slug].items;
    });
    if (!usable.length) {
      card.appendChild(el("p", "exam__note",
        "No certification in the bank has enough questions for a full-length " +
        "sitting. The drill on the practice engine still works."));
      mount.appendChild(card);
      return;
    }
    if (!EXAMS[pick.value]) pick.value = (wanted && usable.indexOf(wanted) !== -1) ? wanted : usable[0];
    card.appendChild(label);
    card.appendChild(pick);

    var facts = el("div", "exam__facts");
    function paintFacts() {
      var e = EXAMS[pick.value] || EXAMS[usable[0]];
      facts.innerHTML = "";
      [["Exam code", e.code],
       ["Items", e.items === e.scored ? String(e.items) : e.items + ", of which " + e.scored + " are scored"],
       ["Testing time", e.minutes + " minutes"],
       ["Seat time", (e.minutes + AGREE_SECONDS / 60) + " minutes, including the agreement"],
       ["Pace", (e.minutes * 60 / e.items).toFixed(0) + " seconds an item"],
       ["Passing score", PASS + " on a scale of " + SCALE_LO + " to " + SCALE_HI.toLocaleString("en-US")]
      ].forEach(function (r) {
        var row = el("div", "exam__fact");
        row.appendChild(el("span", "exam__fact-k", r[0]));
        row.appendChild(el("span", "exam__fact-v", r[1]));
        facts.appendChild(row);
      });
    }
    pick.addEventListener("change", paintFacts);
    paintFacts();
    card.appendChild(facts);

    card.appendChild(el("h3", "exam__sub", "What is enforced"));
    var enforced = el("ul", "exam__list");
    [
      "The exam opens in full screen. Leaving full screen hides the paper until you return, and the clock keeps running.",
      "The clock is a deadline, not a stopwatch. Closing the tab, reloading, or walking away does not pause it and does not give a second back.",
      "Copy, cut, paste, right click, print, find and the developer shortcuts are blocked during the sitting.",
      "Switching tab or leaving the window is counted. So is every item above. The counts are printed on your score report.",
      "There is no pause. The only ways out are submitting and abandoning, and both are scored."
    ].forEach(function (t) { enforced.appendChild(el("li", null, t)); });
    card.appendChild(enforced);

    card.appendChild(el("h3", "exam__sub", "What cannot be enforced"));
    card.appendChild(el("p", "exam__note",
      "There is no camera and no microphone, nothing leaves your browser, and this " +
      "page cannot see your desk, your phone, or a second machine. The question bank " +
      "is a public file in this repository and anyone can open it. A score you got " +
      "around any of that is a score about nothing, so the honest use of this page " +
      "is to sit it the way you intend to sit the real one."));

    card.appendChild(el("h3", "exam__sub", "Candidate"));
    var nameLabel = el("label", "exam__label", "Name for the score report");
    nameLabel.setAttribute("for", "exam-name");
    var nameBox = el("input", "exam__select");
    nameBox.id = "exam-name";
    nameBox.type = "text";
    nameBox.maxLength = 60;
    nameBox.placeholder = "As it appears on your photo ID";
    try { nameBox.value = localStorage.getItem(NAME_KEY) || ""; } catch (err) { /* ignore */ }
    card.appendChild(nameLabel);
    card.appendChild(nameBox);
    card.appendChild(el("p", "exam__note",
      "Optional, and it never leaves your browser. The real exam prints the name " +
      "on your Pearson profile, which has to match your photo ID exactly, so it is " +
      "worth getting into the habit of checking it."));

    card.appendChild(el("h3", "exam__sub", "Before you begin"));
    var conditions = [
      "I have the full seat time free and will not be interrupted.",
      "Closed book: no notes, no documentation, no search, no second device, no AI assistant.",
      "I understand the clock does not stop for any reason, including closing this page.",
      "I understand this is a community practice tool, not an Anthropic or Pearson VUE exam, and the result has no standing."
    ];
    var boxes = [], list = el("div", "exam__checks");
    conditions.forEach(function (text, i) {
      var row = el("label", "exam__check");
      var box = el("input");
      box.type = "checkbox"; box.id = "exam-cond-" + i;
      boxes.push(box);
      row.appendChild(box);
      row.appendChild(el("span", null, text));
      list.appendChild(row);
    });
    card.appendChild(list);

    var go = el("button", "exam__button exam__button--primary", "Check in");
    go.type = "button";
    go.disabled = true;
    boxes.forEach(function (b) {
      b.addEventListener("change", function () {
        go.disabled = !boxes.every(function (x) { return x.checked; });
      });
    });
    go.addEventListener("click", function () {
      var who = nameBox.value.trim().slice(0, 60);
      try { localStorage.setItem(NAME_KEY, who); } catch (err) { /* ignore */ }
      startAgreement(EXAMS[pick.value] ? pick.value : usable[0], who);
    });
    card.appendChild(go);

    mount.appendChild(card);
  }

  /* ------------------------------------------------------------- agreement */
  /* The real appointment spends time here before the exam clock starts, which
     is why seat time exceeds testing time. Modeled rather than skipped. */

  function startAgreement(slug, who) {
    var e = EXAMS[slug];
    var pool = BANK.questions.filter(function (q) { return q.exam === slug; });
    var picked = shuffle(pool.slice()).slice(0, e.items);

    var unscored = {};
    if (e.scored < e.items) {
      shuffle(picked.map(function (_, i) { return i; }))
        .slice(0, e.items - e.scored)
        .forEach(function (i) { unscored[i] = true; });
    }

    S = {
      slug: slug, exam: e, phase: "agreement",
      items: picked.map(function (q, i) {
        var order = shuffle(Object.keys(q.options).sort());
        var pairs = order.map(function (k) {
          return { text: q.options[k], correct: k === q.answer };
        });
        return { q: q, order: order, pairs: pairs,
                 answer: pairs.findIndex(function (p) { return p.correct; }),
                 given: null, flagged: false, unscored: !!unscored[i] };
      }),
      index: 0,
      agreeEndsAt: Date.now() + AGREE_SECONDS * 1000,
      endsAt: Date.now() + AGREE_SECONDS * 1000 + e.minutes * 60000,
      startedAt: null, incidents: {}, submitted: false, who: who || ""
    };
    save();
    lock();
    goFullscreen().then(renderAgreement);
  }

  function renderAgreement() {
    mount.innerHTML = "";
    var card = el("div", "exam__card exam__card--sitting");

    var bar = el("div", "exam__topbar");
    bar.appendChild(el("span", "exam__count", "Candidate agreement"));
    bar.appendChild(el("span", "exam__answered", S.exam.name + "  (" + S.exam.code + ")"));
    var timer = el("span", "exam__timer");
    bar.appendChild(timer);
    card.appendChild(bar);

    card.appendChild(el("p", "exam__lead",
      "The real exam asks you to accept its terms before the testing clock starts, " +
      "and gives you a few minutes to do it. This does the same. Your " +
      S.exam.minutes + " minutes begin when you accept, not now."));

    var terms = el("div", "exam__terms");
    [
      ["Confidentiality", "The real exam's questions, answer options and scenarios are confidential under a non-disclosure agreement that names study groups and online forums explicitly. The questions in this simulator are original and are not exam content, but the habit is the point: do not seek, share or reproduce real items."],
      ["Closed book", "No notes, no documentation, no browser search, no translation tool, no second device, no AI assistant, and nobody else in the room."],
      ["Conduct", "No copying, recording, photographing or transcribing any part of the paper. The usual shortcuts for doing so are blocked during the sitting and attempts are recorded."],
      ["The clock", "Testing time is " + S.exam.minutes + " minutes and does not pause for any reason. Closing this page does not stop it. At zero the paper submits itself as it stands."],
      ["Scoring", "A scaled score between " + SCALE_LO + " and " + SCALE_HI.toLocaleString("en-US") + ", passing at " + PASS + ". Unanswered items score zero, and there is no penalty for a wrong answer over a blank one, so answer everything."],
      ["Standing", "This is a community practice tool. It is not an Anthropic product, not a Pearson VUE delivery, and the result has no standing of any kind."]
    ].forEach(function (t) {
      var row = el("div", "exam__term");
      row.appendChild(el("p", "exam__term-k", t[0]));
      row.appendChild(el("p", "exam__term-v", t[1]));
      terms.appendChild(row);
    });
    card.appendChild(terms);

    var nav = el("div", "exam__nav");
    var accept = el("button", "exam__button exam__button--primary", "I accept. Start the exam");
    accept.type = "button";
    accept.addEventListener("click", beginSitting);
    nav.appendChild(accept);

    var decline = el("button", "exam__button", "Decline and leave");
    decline.type = "button";
    decline.addEventListener("click", function () {
      if (window.confirm("Decline the agreement? The sitting ends and nothing is scored.")) {
        clearSaved(); S = null; unlock(); renderSetup();
      }
    });
    nav.appendChild(decline);
    card.appendChild(nav);

    mount.appendChild(card);
    paintGate();

    stopClock();
    function paint() {
      var left = Math.round((S.agreeEndsAt - Date.now()) / 1000);
      timer.textContent = clock(left);
      timer.classList.toggle("is-low", left <= 60);
      if (left <= 0) { stopClock(); beginSitting(); }
    }
    paint();
    ticker = setInterval(paint, 1000);
  }

  function beginSitting() {
    stopClock();
    S.phase = "sitting";
    S.startedAt = Date.now();
    S.endsAt = Date.now() + S.exam.minutes * 60000;
    save();
    renderItem();
  }

  /* ------------------------------------------------------------------ exam */

  function stopClock() { if (ticker) { clearInterval(ticker); ticker = null; } }
  function startClock(node) {
    stopClock();
    function paint() {
      var left = Math.round((S.endsAt - Date.now()) / 1000);
      node.textContent = clock(left);
      node.classList.toggle("is-low", left <= 300);
      node.classList.toggle("is-out", left <= 60);
      if (left <= 0) { stopClock(); submit("expired"); }
    }
    paint();
    ticker = setInterval(paint, 1000);
  }
  function answeredCount() {
    return S.items.filter(function (i) { return i.given !== null; }).length;
  }

  function renderItem() {
    var item = S.items[S.index];
    mount.innerHTML = "";
    var card = el("div", "exam__card exam__card--sitting");

    var bar = el("div", "exam__topbar");
    bar.appendChild(el("span", "exam__count", "Item " + (S.index + 1) + " of " + S.items.length));
    bar.appendChild(el("span", "exam__answered",
      answeredCount() + " answered, " + (S.items.length - answeredCount()) + " left"));
    var timer = el("span", "exam__timer");
    bar.appendChild(timer);
    card.appendChild(bar);

    var prog = el("div", "exam__progress");
    var fill = el("div", "exam__progress-fill");
    fill.style.width = Math.round(100 * (S.index + 1) / S.items.length) + "%";
    prog.appendChild(fill);
    card.appendChild(prog);

    if (item.flagged) card.appendChild(el("p", "exam__flagnote", "Flagged for review"));
    card.appendChild(el("p", "exam__question", item.q.question));

    var opts = el("div", "exam__options");
    item.pairs.forEach(function (pair, i) {
      var b = el("button", "exam__option", LETTERS[i] + ".  " + pair.text);
      b.type = "button";
      if (item.given === i) b.classList.add("is-selected");
      b.addEventListener("click", function () {
        item.given = (item.given === i) ? null : i;
        save(); renderItem();
      });
      opts.appendChild(b);
    });
    card.appendChild(opts);

    var nav = el("div", "exam__nav");

    var flag = el("button", "exam__button exam__button--flag", item.flagged ? "Unflag" : "Flag for review");
    flag.type = "button";
    if (item.flagged) flag.classList.add("is-on");
    flag.addEventListener("click", function () { item.flagged = !item.flagged; save(); renderItem(); });
    nav.appendChild(flag);

    var back = el("button", "exam__button", "Previous");
    back.type = "button";
    back.disabled = S.index === 0;
    back.addEventListener("click", function () { S.index--; save(); renderItem(); });
    nav.appendChild(back);

    var next = el("button", "exam__button exam__button--primary", "Next");
    next.type = "button";
    next.disabled = S.index === S.items.length - 1;
    next.addEventListener("click", function () { S.index++; save(); renderItem(); });
    nav.appendChild(next);

    var rev = el("button", "exam__button", "Review all");
    rev.type = "button";
    rev.addEventListener("click", function () { S.phase = "review"; save(); renderReview(); });
    nav.appendChild(rev);

    card.appendChild(nav);
    card.appendChild(el("p", "exam__hint",
      "Keys: A to D select, arrow keys move between items."));
    mount.appendChild(card);
    startClock(timer);
    paintGate();
  }

  function renderReview() {
    mount.innerHTML = "";
    var card = el("div", "exam__card exam__card--sitting");

    var bar = el("div", "exam__topbar");
    bar.appendChild(el("span", "exam__count", "Review"));
    bar.appendChild(el("span", "exam__answered",
      answeredCount() + " of " + S.items.length + " answered, " +
      S.items.filter(function (i) { return i.flagged; }).length + " flagged"));
    var timer = el("span", "exam__timer");
    bar.appendChild(timer);
    card.appendChild(bar);

    card.appendChild(el("p", "exam__lead",
      "Every item in the paper. Click one to go back to it. Unanswered items " +
      "score zero and a wrong answer costs no more than a blank, so answer all of them."));

    var key = el("div", "exam__key");
    [["is-done", "answered"], ["is-todo", "unanswered"], ["is-flag", "flagged"]].forEach(function (k) {
      var tag = el("span", "exam__key-item");
      tag.appendChild(el("span", "exam__dot " + k[0]));
      tag.appendChild(el("span", null, k[1]));
      key.appendChild(tag);
    });
    card.appendChild(key);

    var grid = el("div", "exam__grid");
    S.items.forEach(function (item, i) {
      var cls = "exam__cell " + (item.given !== null ? "is-done" : "is-todo");
      if (item.flagged) cls += " is-flag";
      var b = el("button", cls, String(i + 1));
      b.type = "button";
      b.addEventListener("click", function () { S.index = i; S.phase = "sitting"; save(); renderItem(); });
      grid.appendChild(b);
    });
    card.appendChild(grid);

    var nav = el("div", "exam__nav");
    var back = el("button", "exam__button", "Back to the paper");
    back.type = "button";
    back.addEventListener("click", function () { S.phase = "sitting"; save(); renderItem(); });
    nav.appendChild(back);

    var done = el("button", "exam__button exam__button--primary", "Submit the exam");
    done.type = "button";
    done.addEventListener("click", function () {
      var left = S.items.length - answeredCount();
      var warn = left
        ? plural(left, "item") + " unanswered, and each scores zero. Submit anyway?"
        : "Submit the exam? Nothing can be changed afterwards.";
      if (window.confirm(warn)) submit("submitted");
    });
    nav.appendChild(done);
    card.appendChild(nav);

    mount.appendChild(card);
    startClock(timer);
    paintGate();
  }


  /* ----------------------------------------------------------------- cards */
  /*
   * Two images, drawn on a canvas so they download without a server: a full
   * score report to keep, and a short card sized for a feed.
   *
   * Both say "practice result" on the image itself and name the repository as
   * the source. A card that travels without its disclaimer is a card that
   * eventually gets mistaken for a credential, and this program has a real
   * credential with a real badge that this must never be confused with.
   */
  var CARD_PAPER = "#faf9f5", CARD_INK = "#1f1e1b", CARD_BODY = "#3d3a35",
      CARD_MUTED = "#6b6862", CARD_RULE = "#e0ddd4", CARD_ACCENT = "#c15f3c",
      CARD_PASS = "#4f7d8c";

  function roundRect(c, x, y, w, h, r) {
    c.beginPath();
    c.moveTo(x + r, y);
    c.arcTo(x + w, y, x + w, y + h, r);
    c.arcTo(x + w, y + h, x, y + h, r);
    c.arcTo(x, y + h, x, y, r);
    c.arcTo(x, y, x + w, y, r);
    c.closePath();
  }

  /* The Claude symbol, drawn rather than fetched, so a card never waits on a
     network request and never taints the canvas. */
  function mark(c, cx, cy, r) {
    c.save();
    c.strokeStyle = CARD_ACCENT;
    c.lineCap = "round";
    c.lineWidth = Math.max(2, r * 0.17);
    for (var i = 0; i < 11; i++) {
      var a = (Math.PI * 2 * i) / 11 - Math.PI / 2;
      var inner = r * 0.22, outer = r * (i % 2 ? 0.82 : 1);
      c.beginPath();
      c.moveTo(cx + Math.cos(a) * inner, cy + Math.sin(a) * inner);
      c.lineTo(cx + Math.cos(a) * outer, cy + Math.sin(a) * outer);
      c.stroke();
    }
    c.restore();
  }

  function wrap(c, text, x, y, maxW, lh, limit) {
    var words = String(text).split(" "), line = "", lines = 0;
    for (var i = 0; i < words.length; i++) {
      var test = line ? line + " " + words[i] : words[i];
      if (c.measureText(test).width > maxW && line) {
        c.fillText(line, x, y); y += lh; line = words[i];
        if (++lines >= (limit || 99) - 1) break;
      } else { line = test; }
    }
    c.fillText(line, x, y);
    return y + lh;
  }

  function stamp() {
    var d = new Date();
    var months = ["January", "February", "March", "April", "May", "June", "July",
                  "August", "September", "October", "November", "December"];
    return d.getDate() + " " + months[d.getMonth()] + " " + d.getFullYear();
  }

  function reportCard(data) {
    var W = 1200, rows = data.domains.length;
    var H = 760 + rows * 52;
    var cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    var c = cv.getContext("2d");

    c.fillStyle = CARD_PAPER; c.fillRect(0, 0, W, H);
    c.fillStyle = CARD_ACCENT; c.fillRect(0, 0, W, 8);

    mark(c, 92, 104, 30);
    c.fillStyle = CARD_ACCENT;
    c.font = "700 20px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("CLAUDE CERTIFICATIONS", 140, 96);
    c.fillStyle = CARD_INK;
    c.font = "600 40px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("Practice score report", 140, 142);

    c.strokeStyle = CARD_RULE; c.lineWidth = 2;
    c.beginPath(); c.moveTo(90, 186); c.lineTo(W - 90, 186); c.stroke();

    var y = 236;
    c.font = "400 22px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillStyle = CARD_MUTED;
    c.fillText("Candidate", 90, y);
    c.fillText("Examination", 90, y + 52);
    c.fillText("Date", 90, y + 104);
    c.fillStyle = CARD_INK;
    c.font = "600 24px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText(data.who || "Practice candidate", 300, y);
    c.fillText(data.exam + "  (" + data.code + ")", 300, y + 52);
    c.fillText(data.date, 300, y + 104);

    /* The verdict block. */
    var by = y + 150;
    roundRect(c, 90, by, W - 180, 150, 8);
    c.fillStyle = "#ffffff"; c.fill();
    c.strokeStyle = data.passed ? CARD_PASS : CARD_ACCENT; c.lineWidth = 2; c.stroke();

    c.textAlign = "center";
    c.fillStyle = CARD_MUTED;
    c.font = "700 20px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText(data.passed ? "PASS" : "DID NOT PASS", W / 2, by + 46);
    c.fillStyle = CARD_INK;
    c.font = "600 72px Georgia, Times New Roman, serif";
    c.fillText(String(data.scaled), W / 2, by + 114);
    c.fillStyle = CARD_MUTED;
    c.font = "400 19px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("scaled score, 100 to 1,000, passing at 720", W / 2, by + 140);
    c.textAlign = "left";

    var ry = by + 214;
    c.fillStyle = CARD_INK;
    c.font = "600 26px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("Percent correct by domain", 90, ry);
    ry += 20;

    data.domains.forEach(function (d) {
      ry += 44;
      c.fillStyle = CARD_BODY;
      c.font = "400 21px Segoe UI, Helvetica, Arial, sans-serif";
      var name = d.name.length > 52 ? d.name.slice(0, 51) + "\u2026" : d.name;
      c.fillText(name, 90, ry);
      var bx = 700, bw = 320;
      c.fillStyle = CARD_RULE;
      roundRect(c, bx, ry - 16, bw, 12, 6); c.fill();
      c.fillStyle = d.pct < 70 ? CARD_ACCENT : CARD_PASS;
      roundRect(c, bx, ry - 16, Math.max(6, bw * d.pct / 100), 12, 6); c.fill();
      c.fillStyle = CARD_INK;
      c.font = "600 20px Segoe UI, Helvetica, Arial, sans-serif";
      c.textAlign = "right";
      c.fillText(d.pct + "%", W - 90, ry);
      c.textAlign = "left";
    });

    ry += 56;
    c.fillStyle = CARD_MUTED;
    c.font = "400 20px Segoe UI, Helvetica, Arial, sans-serif";
    ry = wrap(c, data.summary, 90, ry, W - 180, 30, 3);

    /* Footer, carrying the source and the disclaimer the image must keep. */
    var fy = H - 108;
    c.strokeStyle = CARD_RULE; c.lineWidth = 2;
    c.beginPath(); c.moveTo(90, fy); c.lineTo(W - 90, fy); c.stroke();
    c.fillStyle = CARD_INK;
    c.font = "600 21px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("amey-thakur.github.io/CLAUDE-CERTIFICATIONS", 90, fy + 40);
    c.fillStyle = CARD_MUTED;
    c.font = "400 17px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("A community practice result from a free, open-source study guide. "
      + "Not an official credential and not affiliated with Anthropic.", 90, fy + 70);
    return cv;
  }

  function socialCard(data) {
    var W = 1200, H = 630;
    var cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    var c = cv.getContext("2d");

    c.fillStyle = CARD_PAPER; c.fillRect(0, 0, W, H);
    c.fillStyle = CARD_ACCENT; c.fillRect(0, 0, W, 8);

    mark(c, 86, 92, 26);
    c.fillStyle = CARD_ACCENT;
    c.font = "700 19px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("CLAUDE CERTIFICATIONS  \u00b7  PRACTICE RESULT", 128, 99);

    c.fillStyle = CARD_INK;
    c.font = "600 46px Segoe UI, Helvetica, Arial, sans-serif";
    wrap(c, data.exam, 86, 208, W - 172, 58, 2);

    c.fillStyle = CARD_MUTED;
    c.font = "400 24px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText(data.code + "  \u00b7  " + data.items + " items  \u00b7  "
      + data.minutes + " minutes  \u00b7  " + data.date, 86, 300);

    c.fillStyle = CARD_INK;
    c.font = "600 128px Georgia, Times New Roman, serif";
    c.fillText(String(data.scaled), 86, 440);

    var w = c.measureText(String(data.scaled)).width;
    c.fillStyle = data.passed ? CARD_PASS : CARD_ACCENT;
    c.font = "700 26px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText(data.passed ? "PASS" : "DID NOT PASS", 110 + w, 404);
    c.fillStyle = CARD_MUTED;
    c.font = "400 21px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("scaled, passing at 720", 110 + w, 438);

    if (data.who) {
      c.fillStyle = CARD_BODY;
      c.font = "400 24px Segoe UI, Helvetica, Arial, sans-serif";
      c.fillText(data.who, 86, 492);
    }

    c.strokeStyle = CARD_RULE; c.lineWidth = 2;
    c.beginPath(); c.moveTo(86, H - 96); c.lineTo(W - 86, H - 96); c.stroke();
    c.fillStyle = CARD_INK;
    c.font = "600 22px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("amey-thakur.github.io/CLAUDE-CERTIFICATIONS", 86, H - 56);
    c.fillStyle = CARD_MUTED;
    c.font = "400 17px Segoe UI, Helvetica, Arial, sans-serif";
    c.fillText("Free, open source, and not affiliated with Anthropic. "
      + "A practice result, not a credential.", 86, H - 26);
    return cv;
  }

  function download(canvas, filename) {
    try {
      canvas.toBlob(function (blob) {
        var a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
      }, "image/png");
    } catch (err) { window.alert("This browser would not export the card."); }
  }

  /* ---------------------------------------------------------------- report */

  function submit(how) {
    if (!S || S.submitted) return;
    S.submitted = true;
    stopClock();
    unlock();
    clearSaved();

    var scored = S.items.filter(function (i) { return !i.unscored; });
    var right = scored.filter(function (i) { return i.given === i.answer; }).length;
    var frac = scored.length ? right / scored.length : 0;
    var scaled = Math.round(SCALE_LO + (SCALE_HI - SCALE_LO) * frac);
    var passed = scaled >= PASS;

    var byDomain = {};
    scored.forEach(function (i) {
      var d = byDomain[i.q.domain] || (byDomain[i.q.domain] = { got: 0, asked: 0 });
      d.asked++;
      if (i.given === i.answer) d.got++;
    });
    var used = S.startedAt ? Math.round((Date.now() - S.startedAt) / 1000) : 0;

    mount.innerHTML = "";
    var card = el("div", "exam__card");

    var head = el("div", "exam__result " + (passed ? "is-pass" : "is-fail"));
    head.appendChild(el("p", "exam__verdict", passed ? "Pass" : "Did not pass"));
    head.appendChild(el("p", "exam__scaled", String(scaled)));
    head.appendChild(el("p", "exam__scaled-note",
      "scaled score, " + SCALE_LO + " to " + SCALE_HI.toLocaleString("en-US") + ", passing at " + PASS));
    card.appendChild(head);

    var ending = how === "expired" ? " The clock ran out and the paper submitted itself."
      : how === "abandoned" ? " You abandoned the sitting and it was scored as it stood." : "";
    card.appendChild(el("p", "exam__lead",
      S.exam.name + " (" + S.exam.code + "). " + right + " of " + scored.length +
      " scored items correct" +
      (S.exam.scored < S.exam.items
        ? ", with " + (S.exam.items - S.exam.scored) + " unscored items excluded" : "") +
      ". Time used " + clock(used) + " of " + S.exam.minutes + " minutes." + ending));

    card.appendChild(el("h3", "exam__sub", "Percent correct by domain"));
    var table = el("table", "exam__table");
    var hr = el("tr");
    ["Domain", "Correct", "Percent"].forEach(function (h) { hr.appendChild(el("th", null, h)); });
    table.appendChild(hr);
    var order = Object.keys(byDomain).sort(function (a, b) {
      return byDomain[a].got / byDomain[a].asked - byDomain[b].got / byDomain[b].asked;
    });
    order.forEach(function (d) {
      var v = byDomain[d], pct = Math.round(100 * v.got / v.asked);
      var tr = el("tr");
      tr.appendChild(el("td", null, d));
      tr.appendChild(el("td", null, v.got + " / " + v.asked));
      var cell = el("td");
      var meter = el("div", "exam__meter");
      var fill = el("div", "exam__meter-fill" + (pct < 70 ? " is-weak" : ""));
      fill.style.width = pct + "%";
      meter.appendChild(fill);
      cell.appendChild(meter);
      cell.appendChild(el("span", "exam__meter-n", pct + "%"));
      tr.appendChild(cell);
      table.appendChild(tr);
    });
    card.appendChild(table);

    if (order.length) {
      card.appendChild(el("p", "exam__note",
        "Weakest domain: " + order[0] + ". On a scaled score a weak heavy domain costs " +
        "more than a strong light one gains, so check its weight in the blueprint " +
        "before you decide where the next hour goes."));
    }

    /* The integrity record. Printed whether or not it is clean, because a
       report that only mentions conditions when they were broken teaches
       nothing on the sittings that went well. */
    card.appendChild(el("h3", "exam__sub", "Conditions during the sitting"));
    var total = incidentTotal();
    if (!total) {
      card.appendChild(el("p", "exam__note",
        "Clean. Full screen was held throughout, the window never lost focus, and " +
        "nothing was copied, pasted or printed. Closed book remains yours to vouch " +
        "for: this page cannot see your desk."));
    } else {
      card.appendChild(el("p", "exam__note",
        plural(total, "incident") + " recorded. If any of them was a lookup, this is " +
        "not a closed-book score and the number above does not mean what it says."));
      var ul = el("ul", "exam__list");
      Object.keys(S.incidents).forEach(function (k) {
        ul.appendChild(el("li", null, (INCIDENT_LABEL[k] || k) + ": " + S.incidents[k]));
      });
      card.appendChild(ul);
    }

    /* Something to keep, and something to post. Both are drawn here rather
       than uploaded anywhere, and both carry the disclaimer on the image. */
    var data = {
      who: S.who, exam: S.exam.name, code: S.exam.code,
      items: S.exam.items, minutes: S.exam.minutes,
      scaled: scaled, passed: passed, date: stamp(),
      domains: order.map(function (d) {
        return { name: d, pct: Math.round(100 * byDomain[d].got / byDomain[d].asked) };
      }),
      summary: right + " of " + scored.length + " scored items correct in " +
        clock(used) + " of " + S.exam.minutes + " minutes. " +
        (total ? plural(total, "condition incident") + " recorded during the sitting."
               : "No condition incidents recorded during the sitting.")
    };
    var slug = S.exam.code.toLowerCase() + "-" + scaled;

    card.appendChild(el("h3", "exam__sub", "Keep it, or share it"));
    card.appendChild(el("p", "exam__note",
      "Both cards are drawn in your browser and downloaded straight to your " +
      "machine. Nothing is uploaded. Each one says on its face that it is a " +
      "practice result rather than a credential, because the image is the part " +
      "that travels without its context."));

    var tools = el("div", "exam__nav");

    var dlFull = el("button", "exam__button exam__button--primary", "Download the score report");
    dlFull.type = "button";
    dlFull.addEventListener("click", function () {
      download(reportCard(data), "claude-practice-report-" + slug + ".png");
    });
    tools.appendChild(dlFull);

    var dlCard = el("button", "exam__button", "Download a card to share");
    dlCard.type = "button";
    dlCard.addEventListener("click", function () {
      download(socialCard(data), "claude-practice-card-" + slug + ".png");
    });
    tools.appendChild(dlCard);

    var copy = el("button", "exam__button", "Copy the post text");
    copy.type = "button";
    copy.addEventListener("click", function () {
      var text = "Practice result on the " + S.exam.name + " (" + S.exam.code +
        ") paper: " + scaled + " scaled" + (passed ? ", a pass" : "") +
        ", " + right + " of " + scored.length + " scored items, full length and timed.\n\n" +
        (order.length ? "Weakest domain: " + order[0] + ".\n\n" : "") +
        "Free, open-source study guide with all five blueprints, 390 practice " +
        "questions and a full-length simulator:\n" +
        "https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/\n\n" +
        "A practice result, not a credential.";
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          copy.textContent = "Copied";
          setTimeout(function () { copy.textContent = "Copy the post text"; }, 2000);
        });
      } else { window.prompt("Copy this:", text); }
    });
    tools.appendChild(copy);
    card.appendChild(tools);

    var again = el("button", "exam__button exam__button--primary", "Sit another exam");
    again.type = "button";
    again.addEventListener("click", function () { S = null; renderSetup(); });
    card.appendChild(again);

    card.appendChild(el("h3", "exam__sub", "Every item, with the reasoning"));
    S.items.forEach(function (item, n) {
      var ok = item.given === item.answer;
      var block = el("div", "exam__review " + (ok ? "is-right" : "is-wrong"));
      var title = (n + 1) + ". " + item.q.question;
      if (item.unscored) title += "   [unscored]";
      block.appendChild(el("p", "exam__review-q", title));
      item.pairs.forEach(function (pair, i) {
        var tag = i === item.answer ? "   (correct)" : (i === item.given ? "   (your answer)" : "");
        var line = el("p", "exam__review-o", LETTERS[i] + ".  " + pair.text + tag);
        if (i === item.answer) line.classList.add("is-answer");
        block.appendChild(line);
      });
      if (item.given === null) block.appendChild(el("p", "exam__review-o", "Not answered."));
      block.appendChild(el("p", "exam__review-r", item.q.rationale));
      block.appendChild(el("p", "exam__review-d", item.q.domain));
      card.appendChild(block);
    });

    mount.appendChild(card);
    window.scrollTo({ top: mount.offsetTop - 20, behavior: "smooth" });
  }

  fetch("../assets/question-bank.json")
    .then(function (r) { return r.json(); })
    .then(function (data) { BANK = data; boot(); })
    .catch(function () {
      mount.appendChild(el("p", null,
        "The question bank could not be loaded. The written mock exams in each " +
        "certification folder cover the same material."));
    });
})();
