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

  /* icon.js supplies the helper that puts an icon in a button. If it has not
     loaded, or the host has no SVG support at all, this falls back to the
     plain button the page used before, so a missing icon costs an icon and
     not the widget. The Node test harness stubs the DOM and takes this path.
     */
  function ccButton(el, className, label) {
    if (typeof window !== "undefined" && window.ccButton &&
        typeof document.createElementNS === "function") {
      return window.ccButton(el, className, label);
    }
    return el("button", className, label);
  }
  var mount = document.getElementById("exam-app");
  if (!mount) return;

  var LETTERS = ["A", "B", "C", "D", "E", "F"];
  var KEY = "claude-cert-exam-v2", NAME_KEY = "claude-cert-exam-name";

  /* Read from the mirrored exam guides.

     Associate - Foundations, Developer - Foundations and Architect -
     Professional are revised with effect from 7 December 2026: 70 items of
     which 60 are scored, and scenario-based multiple-choice only. Both
     editions are mirrored in this repository, so the table carries both and
     the sitting date decides which one is dealt.

     This was a flat set of literals, which would have run three of the five
     papers at the wrong length from that date, on a page whose whole claim is
     the real item count. Architect - Foundations and Developer - Professional
     are not revised and carry no second edition. */
  var REVISED_FROM = Date.UTC(2026, 11, 7);   /* 7 December 2026, UTC */
  var EXAMS = {
    "associate-foundations":  { code: "CCAO-F", name: "Claude Certified Associate, Foundations",  items: 60, scored: 60, minutes: 120, mixedFormat: true, revised: { items: 70, scored: 60 } },
    "developer-foundations":  { code: "CCDV-F", name: "Claude Certified Developer, Foundations",  items: 53, scored: 53, minutes: 120, mixedFormat: true, revised: { items: 70, scored: 60 } },
    "developer-professional": { code: "CCDV-P", name: "Claude Certified Developer, Professional", items: 70, scored: 60, minutes: 120, mixedFormat: true },
    "architect-foundations":  { code: "CCAR-F", name: "Claude Certified Architect, Foundations",  items: 60, scored: 60, minutes: 120, mixedFormat: true },
    "architect-professional": { code: "CCAR-P", name: "Claude Certified Architect, Professional", items: 63, scored: 63, minutes: 120, mixedFormat: true, revised: { items: 70, scored: 60 } }
  };

  /* Resolved once, against the clock the page is loaded with. A candidate
     sitting on 7 December or later gets the revised paper. */
  (function applyRevision() {
    if (Date.now() < REVISED_FROM) return;
    for (var slug in EXAMS) {
      if (!Object.prototype.hasOwnProperty.call(EXAMS, slug)) continue;
      var e = EXAMS[slug];
      if (!e.revised) continue;
      e.items = e.revised.items;
      e.scored = e.revised.scored;
      e.mixedFormat = false;          /* scenario-based multiple choice only */
      e.isRevised = true;
    }
  }());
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
    shortcut: "used a blocked keyboard shortcut",
    secondtab: "opened the exam in a second tab",
    clock: "the system clock moved during the sitting",
    idle: "left the paper untouched for five minutes",
    devtools: "a developer panel appeared beside the paper",
    restored: "returned to a page the browser had frozen",
    camera: "nobody was in front of the camera",
    cameralost: "the camera stopped during the sitting"
  };

  var BANK = null, S = null, ticker = null, locked = false;

  /* One sitting, one tab. Each tab claims the sitting with an id and a
     heartbeat; a tab that sees a fresher claim from another id knows it is
     the second one and shuts itself behind an overlay. */
  var OWNER_KEY = "claude-cert-exam-owner";
  var TAB_ID = String(Math.floor(Math.random() * 1e9)) + "-" + String(Date.now() % 1e7);
  var BEAT_MS = 2000, STALE_MS = 7000, IDLE_MS = 300000, CLOCK_SLIP_MS = 5000;
  var beater = null, evicted = false, lastTouch = 0, idleFlagged = false;

  var perf = (typeof performance !== "undefined" && performance && performance.now)
    ? performance : null;

  /* Camera presence. Everything here is local: one frame at a time onto a
     canvas, measured, discarded. Nothing is stored and nothing is sent. */
  var CAM_SAMPLE_MS = 2000, CAM_GRACE_MS = 15000;
  var cam = null;   /* { stream, video, canvas, ctx, detector, timer, lastSeen, prev, absent } */

  function cameraSupported() {
    return !!(typeof navigator !== "undefined" && navigator.mediaDevices &&
              navigator.mediaDevices.getUserMedia);
  }

  function startCamera() {
    if (!cameraSupported()) return Promise.resolve(false);
    return navigator.mediaDevices.getUserMedia({
      video: { width: 320, height: 240, facingMode: "user" }, audio: false
    }).then(function (stream) {
      var video = document.createElement("video");
      video.autoplay = true; video.muted = true; video.playsInline = true;
      video.srcObject = stream;
      var canvas = document.createElement("canvas");
      canvas.width = 160; canvas.height = 120;
      var detector = null;
      if (typeof window.FaceDetector === "function") {
        try { detector = new window.FaceDetector({ fastMode: true, maxDetectedFaces: 1 }); }
        catch (err) { detector = null; }
      }
      cam = {
        stream: stream, video: video, canvas: canvas,
        ctx: canvas.getContext("2d"), detector: detector,
        lastSeen: Date.now(), prev: null, absent: false
      };
      stream.getVideoTracks().forEach(function (t) {
        t.addEventListener("ended", function () {
          if (S && !S.submitted) { note("cameralost"); stopCamera(); paintGate(); }
        });
      });
      cam.timer = setInterval(sampleCamera, CAM_SAMPLE_MS);
      return true;
    }).catch(function () { return false; });
  }

  function stopCamera() {
    if (!cam) return;
    if (cam.timer) clearInterval(cam.timer);
    try { cam.stream.getTracks().forEach(function (t) { t.stop(); }); } catch (err) { /* gone */ }
    cam = null;
  }

  /* Presence without a face detector: a frame that is almost black, almost
     uniform, or identical to the one before it is a lens that is covered or
     pointed at nothing. It is a blunt instrument and the page says so. */
  function framePresence(data) {
    var n = data.length / 4, sum = 0, i;
    var gray = new Array(n);
    for (i = 0; i < n; i++) {
      var g = (data[i * 4] * 299 + data[i * 4 + 1] * 587 + data[i * 4 + 2] * 114) / 1000;
      gray[i] = g; sum += g;
    }
    var mean = sum / n, varsum = 0, diff = 0;
    for (i = 0; i < n; i++) varsum += (gray[i] - mean) * (gray[i] - mean);
    var sd = Math.sqrt(varsum / n);
    if (cam.prev) {
      for (i = 0; i < n; i += 4) diff += Math.abs(gray[i] - cam.prev[i]);
      diff = diff / (n / 4);
    } else { diff = 99; }
    cam.prev = gray;
    /* Dark or flat means covered. No change at all over seconds means a
       photograph or an empty room. */
    return mean > 18 && sd > 12 && diff > 0.35;
  }

  function sampleCamera() {
    if (!cam || !S || S.submitted) return;
    var v = cam.video;
    if (!v.videoWidth) return;
    try { cam.ctx.drawImage(v, 0, 0, cam.canvas.width, cam.canvas.height); }
    catch (err) { return; }

    function settle(present) {
      if (present) {
        cam.lastSeen = Date.now();
        if (cam.absent) { cam.absent = false; paintGate(); }
        return;
      }
      if (Date.now() - cam.lastSeen > CAM_GRACE_MS && !cam.absent) {
        cam.absent = true;
        note("camera");
        paintGate();
      }
    }

    if (cam.detector) {
      cam.detector.detect(cam.canvas)
        .then(function (faces) { settle(faces && faces.length > 0); })
        .catch(function () {
          cam.detector = null;   /* fall back for the rest of the sitting */
        });
      return;
    }
    var img;
    try { img = cam.ctx.getImageData(0, 0, cam.canvas.width, cam.canvas.height); }
    catch (err) { return; }
    settle(framePresence(img.data));
  }

  function claimTab() {
    try {
      localStorage.setItem(OWNER_KEY, JSON.stringify({ id: TAB_ID, beat: Date.now() }));
    } catch (err) { /* storage refused; single-tab cannot be enforced */ }
  }
  function readOwner() {
    try { return JSON.parse(localStorage.getItem(OWNER_KEY) || "null"); }
    catch (err) { return null; }
  }
  function heartbeat() {
    if (!S || S.submitted) return;
    var owner = readOwner();
    if (owner && owner.id !== TAB_ID && Date.now() - owner.beat < STALE_MS) {
      if (!evicted) { evicted = true; note("secondtab"); paintGate(); }
      return;                       /* the other tab owns it; stop beating */
    }
    if (evicted) { evicted = false; paintGate(); }
    claimTab();

    /* The wall clock against a monotonic one. If the computer's clock moves
       and the elapsed real time does not, the deadline is being tampered
       with, and the shorter of the two budgets is the one that counts. */
    if (perf && S.perfStart !== undefined && S.perfBudget !== undefined) {
      var wallLeft = S.endsAt - Date.now();
      var perfLeft = S.perfBudget - (perf.now() - S.perfStart);
      if (wallLeft - perfLeft > CLOCK_SLIP_MS) {
        note("clock");
        S.endsAt = Date.now() + Math.max(0, perfLeft);   /* give nothing back */
        save();
      }
    }

    if (S.phase === "sitting" && lastTouch && Date.now() - lastTouch > IDLE_MS) {
      if (!idleFlagged) { idleFlagged = true; note("idle"); }
    }
  }
  function touch() { lastTouch = Date.now(); idleFlagged = false; }

  /* Anchor the monotonic budget to whatever the wall clock says is left.
     Called when a sitting starts and again whenever one resumes. */
  function anchorClock() {
    if (!perf || !S) return;
    S.perfStart = perf.now();
    S.perfBudget = Math.max(0, S.endsAt - Date.now());
  }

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
    touch();
    var k = (e.key || "").toLowerCase();
    if (k === "contextmenu") { e.preventDefault(); note("context"); return; }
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
  function onResize() {
    /* Only meaningful in full screen, where the browser's own chrome should
       take almost nothing. A large gap there is usually a docked panel. */
    if (!S || S.submitted || !document.fullscreenElement) return;
    var dw = (window.outerWidth || 0) - (window.innerWidth || 0);
    var dh = (window.outerHeight || 0) - (window.innerHeight || 0);
    if (dw > 220 || dh > 220) {
      if (!S._devtools) { S._devtools = true; note("devtools"); }
    } else { S._devtools = false; }
  }
  function onPageShow(e) {
    /* Restored from the back-forward cache: the page was away and is now
       back, with a clock that did not care. */
    if (e && e.persisted && S && !S.submitted) { note("restored"); anchorClock(); }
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
    window.addEventListener("resize", onResize);
    window.addEventListener("pageshow", onPageShow);
    document.addEventListener("pointerdown", touch, true);
    document.addEventListener("dragstart", onContext);
    document.body.classList.add("exam-locked");
    touch();
    claimTab();
    if (beater) clearInterval(beater);
    beater = setInterval(heartbeat, BEAT_MS);
  }
  function unlock() {
    locked = false;
    stopCamera();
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
    window.removeEventListener("resize", onResize);
    window.removeEventListener("pageshow", onPageShow);
    document.removeEventListener("pointerdown", touch, true);
    document.removeEventListener("dragstart", onContext);
    if (beater) { clearInterval(beater); beater = null; }
    try {
      var owner = readOwner();
      if (owner && owner.id === TAB_ID) localStorage.removeItem(OWNER_KEY);
    } catch (err) { /* nothing to do */ }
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
    var outOfFull = locked && !document.fullscreenElement && S && !S.submitted;
    var noFace = !!(cam && cam.absent && S && !S.submitted);
    var need = evicted || outOfFull || noFace;
    if (!need) { if (gate) gate.remove(); return; }
    if (gate) {
      var want = evicted ? "tab" : (outOfFull ? "full" : "face");
      if (gate.dataset && gate.dataset.kind === want) return;
      gate.remove();
    }
    gate = el("div", "exam__gate");
    gate.id = "exam-gate";
    var kind = evicted ? "tab" : (outOfFull ? "full" : "face");
    if (gate.dataset) gate.dataset.kind = kind;
    var box = el("div", "exam__gate-box");
    if (kind === "face") {
      box.appendChild(el("p", "exam__gate-title", "Nobody is in front of the camera"));
      box.appendChild(el("p", "exam__gate-text",
        "The paper is hidden because the camera stopped seeing anyone at the desk. " +
        "This has been recorded and appears on your score report. The clock has not " +
        "stopped. Sit back in view and the paper returns within a few seconds."));
    } else if (evicted) {
      box.appendChild(el("p", "exam__gate-title", "This exam is open in another tab"));
      box.appendChild(el("p", "exam__gate-text",
        "A sitting runs in one window. Another tab is holding this one, so this " +
        "copy is closed to stop two papers running at once. It has been recorded. " +
        "Close the other tab and this one will take over within a few seconds."));
    } else {
      box.appendChild(el("p", "exam__gate-title", "Full screen is required"));
      box.appendChild(el("p", "exam__gate-text",
        "The paper is hidden because the window left full screen. This has been " +
        "recorded and appears on your score report. The clock has not stopped."));
      var back = ccButton(el, "exam__button exam__button--primary", "Return to the exam");
      back.type = "button";
      back.addEventListener("click", function () { goFullscreen().then(paintGate); });
      box.appendChild(back);
    }
    var quit = ccButton(el, "exam__button", "Abandon this sitting");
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

    var go = ccButton(el, "exam__button exam__button--primary", "Resume the sitting");
    go.type = "button";
    go.addEventListener("click", function () {
      S = rebuild(saved);
      if (!S) { clearSaved(); renderSetup(); return; }
      note("reload");
      lock();
      anchorClock();
      goFullscreen().then(function () {
        S.phase = "sitting"; save();
        renderItem();
      });
    });
    card.appendChild(go);

    var drop = ccButton(el, "exam__button", "Discard it and start again");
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
       ["Edition", e.isRevised
          ? "revised, effective 7 December 2026"
          : (e.revised ? "current, until 6 December 2026" : "current")],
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

    var wantCam = el("input");
    if (cameraSupported()) {
      card.appendChild(el("h3", "exam__sub", "Camera check, optional"));
      var camRow = el("label", "exam__check");
      wantCam.type = "checkbox";
      camRow.appendChild(wantCam);
      camRow.appendChild(el("span", null,
        "Use my camera to check somebody is still at the desk. The paper freezes " +
        "if nobody is in view for fifteen seconds."));
      card.appendChild(camRow);
      card.appendChild(el("p", "exam__note",
        "Off by default, and your browser will ask before anything turns on. One " +
        "frame at a time is measured in this page and thrown away: nothing is " +
        "recorded, stored, or sent anywhere, by this page or by anybody else. " +
        "It checks that a person is there, not who they are. Where your browser " +
        "offers a face detector it uses it, and otherwise it can only tell that " +
        "the lens is not covered, dark, or pointed at a still empty room."));
    }

    var go = ccButton(el, "exam__button exam__button--primary", "Check in");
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
      var useCam = cameraSupported() && wantCam.checked;
      startAgreement(EXAMS[pick.value] ? pick.value : usable[0], who, useCam);
    });
    card.appendChild(go);

    mount.appendChild(card);
  }

  /* ------------------------------------------------------------ the paper */
  /* The draw was shuffle the whole pool and take the first N, which deals the
     pool's proportions and not the blueprint's. Measured on the bank before
     this changed: Architect - Foundations publishes 27% for its heaviest
     domain and single sittings dealt it anywhere from 10 to 22 items of 60,
     and Developer - Foundations over-weighted one domain by five items every
     time. The length was right and the shape was not, on a page whose whole
     claim is that it matches the real paper, and the per-domain breakdown on
     the score report is only usable as study guidance if the proportions are
     the ones the real report will use.

     The share per domain is computed in build_question_bank.py and published
     with the bank, so the page and the checks read one source. */
  function dealPaper(slug, pool, items) {
    var blueprint = BANK.exams[slug] && BANK.exams[slug].domains;
    if (!blueprint || !blueprint.length) return shuffle(pool.slice()).slice(0, items);

    var byDomain = {};
    pool.forEach(function (q) {
      (byDomain[q.domain] = byDomain[q.domain] || []).push(q);
    });

    var picked = [], missing = 0;
    blueprint.forEach(function (d) {
      var available = shuffle((byDomain[d.name] || []).slice());
      var want = d.onPaper;
      if (available.length < want) missing += want - available.length;
      picked = picked.concat(available.slice(0, want));
    });

    /* A bank that cannot fill a domain's share is a content gap, not a reason
       to deal a short paper: top up from whatever is left so the candidate
       still sits the right number of items. check_question_domains.py fails
       the build when this happens, so it should not reach a reader. */
    if (missing > 0 || picked.length < items) {
      var taken = {};
      picked.forEach(function (q) { taken[q.id] = true; });
      shuffle(pool.filter(function (q) { return !taken[q.id]; }))
        .slice(0, items - picked.length)
        .forEach(function (q) { picked.push(q); });
    }

    /* Dealt by domain, sat in a mixed order, as the real paper is. */
    return shuffle(picked).slice(0, items);
  }

  /* ------------------------------------------------------------- agreement */
  /* The real appointment spends time here before the exam clock starts, which
     is why seat time exceeds testing time. Modeled rather than skipped. */

  function startAgreement(slug, who, useCam) {
    var e = EXAMS[slug];
    var pool = BANK.questions.filter(function (q) { return q.exam === slug; });
    var picked = dealPaper(slug, pool, e.items);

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
    var ready = useCam ? startCamera() : Promise.resolve(false);
    ready.then(function (on) {
      S.camera = !!on;
      if (useCam && !on) {
        window.alert("The camera could not be started, so the sitting runs without it.");
      }
      return goFullscreen();
    }).then(renderAgreement);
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

    /* The part that is about this paper rather than about conduct. */
    var pace = Math.round(S.exam.minutes * 60 / S.exam.items);
    var half = Math.ceil(S.exam.items / 2);
    card.appendChild(el("h3", "exam__sub", "Your paper, before you open it"));
    var brief = el("div", "exam__terms");
    [
      ["Length and pace",
       S.exam.items + " items in " + S.exam.minutes + " minutes is " + pace +
       " seconds each. The halfway marker is item " + half + " at " +
       Math.round(S.exam.minutes / 2) + " minutes. If you are behind there, " +
       "start answering faster rather than hoping to catch up at the end."],
      ["Scored and unscored",
       S.exam.scored < S.exam.items
         ? S.exam.items + " items appear and " + S.exam.scored + " of them count. " +
           "You are not told which, so treat every item as if it counts, because " +
           "for all you can tell it does."
         : "Every one of the " + S.exam.items + " items counts toward your score."],
      ["Guessing",
       "There is no penalty for a wrong answer over a blank one, and an " +
       "unanswered item scores zero. Never leave one empty. If you are stuck, " +
       "eliminate what you can, choose, flag it, and move."],
      ["Item format",
       S.exam.mixedFormat
         ? "The real paper mixes single-answer and multiple-response items, and each " +
           "one states how many options to select. An item asking for two that gets " +
           "one is wrong, not half right. Every item in this simulator is " +
           "single-answer, so that reading habit is not drilled here."
         : "From 7 December 2026 this paper is scenario-based multiple-choice only, " +
           "so there are no multiple-response items to count options for. Every item " +
           "sets a situation first and asks what to do about it; read the scenario " +
           "before the options, because the options are written to be plausible " +
           "answers to a different reading of it."],
      ["Flag and review",
       "Flagging costs nothing and changes nothing about the item. Use it freely. " +
       "The review screen shows every item at once, which is the fastest way to " +
       "find what you skipped with four minutes left."],
      ["Moving around",
       "You can go back to any item and change any answer until you submit. " +
       "Keys A to D select an option and the arrow keys move between items."],
      ["If the network drops, or the browser dies",
       "This sitting is kept in your browser, so reopening the page resumes it " +
       "with your answers intact. The clock is not kept waiting: whatever time " +
       "passed is gone, and that is deliberate, because it is what the real exam " +
       "does to you. On the real exam, an online session usually survives a " +
       "reconnection and the proctor can restore it; if it cannot be restored, " +
       "Pearson VUE handles the incident and you contact them, not Anthropic."],
      ["If an item looks wrong",
       "On the real exam you can report a faulty item. It is a separate route " +
       "from an appeal, it is open to everyone, and it never counts against you. " +
       "Here, open an issue on the repository and the question gets fixed."],
      ["When you submit",
       "Nothing can be changed afterwards. You get a scaled score, a pass or " +
       "fail against 720, and percent correct for every domain. The domain " +
       "breakdown is the part worth reading first."]
    ].forEach(function (t) {
      var row = el("div", "exam__term");
      row.appendChild(el("p", "exam__term-k", t[0]));
      row.appendChild(el("p", "exam__term-v", t[1]));
      brief.appendChild(row);
    });
    card.appendChild(brief);

    var ack = el("label", "exam__check");
    var ackBox = el("input");
    ackBox.type = "checkbox";
    ack.appendChild(ackBox);
    ack.appendChild(el("span", null,
      "I have read the agreement and the briefing above."));
    card.appendChild(ack);

    var nav = el("div", "exam__nav");
    var accept = ccButton(el, "exam__button exam__button--primary", "I accept. Start the exam");
    accept.disabled = true;
    ackBox.addEventListener("change", function () { accept.disabled = !ackBox.checked; });
    accept.type = "button";
    accept.addEventListener("click", beginSitting);
    nav.appendChild(accept);

    var decline = ccButton(el, "exam__button", "Decline and leave");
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

  /* Reaching zero on the agreement starts the paper anyway, as the real
     appointment does. The briefing is compulsory to pass by hand, not a way
     to hold the clock. */
  function beginSitting() {
    stopClock();
    S.phase = "sitting";
    S.startedAt = Date.now();
    S.endsAt = Date.now() + S.exam.minutes * 60000;
    anchorClock();
    touch();
    save();
    renderItem();
  }

  /* ------------------------------------------------------------------ exam */

  function stopClock() { if (ticker) { clearInterval(ticker); ticker = null; } }
  function startClock(node) {
    stopClock();
    function paint() {
      /* The shorter of the wall budget and the monotonic one, so moving the
         system clock forward cannot end the exam early and moving it back
         cannot extend it. */
      var wallLeft = S.endsAt - Date.now();
      var left = wallLeft;
      if (perf && S.perfStart !== undefined && S.perfBudget !== undefined) {
        left = Math.min(wallLeft, S.perfBudget - (perf.now() - S.perfStart));
      }
      left = Math.round(left / 1000);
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

    var flag = ccButton(el, "exam__button exam__button--flag",
      item.flagged ? "Unflag" : "Flag for review");
    flag.type = "button";
    if (item.flagged) flag.classList.add("is-on");
    flag.addEventListener("click", function () { item.flagged = !item.flagged; save(); renderItem(); });
    nav.appendChild(flag);

    var back = ccButton(el, "exam__button", "Previous");
    back.type = "button";
    back.disabled = S.index === 0;
    back.addEventListener("click", function () { S.index--; save(); renderItem(); });
    nav.appendChild(back);

    var next = ccButton(el, "exam__button exam__button--primary", "Next");
    next.type = "button";
    next.disabled = S.index === S.items.length - 1;
    next.addEventListener("click", function () { S.index++; save(); renderItem(); });
    nav.appendChild(next);

    var rev = ccButton(el, "exam__button", "Review all");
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
    var back = ccButton(el, "exam__button", "Back to the paper");
    back.type = "button";
    back.addEventListener("click", function () { S.phase = "sitting"; save(); renderItem(); });
    nav.appendChild(back);

    var done = ccButton(el, "exam__button exam__button--primary", "Submit the exam");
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
      CARD_PASS = "#7d8c5c";   /* the house olive: green reads as a pass, and
                              coral above reads as a fail, which is what
                              the printed sample in the README does too */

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
    c.fillText("scaled score, " + SCALE_LO + " to " + SCALE_HI.toLocaleString()
      + ", passing at " + PASS, W / 2, by + 140);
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
    var camLine = S.camera
      ? " The camera check was on throughout."
      : " The camera check was off, so nothing watched the desk.";
    if (!total) {
      card.appendChild(el("p", "exam__note",
        "Clean. Full screen was held throughout, the window never lost focus, and " +
        "nothing was copied, pasted or printed." + camLine +
        " Closed book remains yours to vouch for."));
    } else {
      card.appendChild(el("p", "exam__note",
        plural(total, "incident") + " recorded." + camLine +
        " If any of them was a lookup, this is not a closed-book score and the " +
        "number above does not mean what it says."));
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

    var dlFull = ccButton(el, "exam__button exam__button--primary", "Download the score report");
    dlFull.type = "button";
    dlFull.addEventListener("click", function () {
      download(reportCard(data), "claude-practice-report-" + slug + ".png");
    });
    tools.appendChild(dlFull);

    var dlCard = ccButton(el, "exam__button", "Download a card to share");
    dlCard.type = "button";
    dlCard.addEventListener("click", function () {
      download(socialCard(data), "claude-practice-card-" + slug + ".png");
    });
    tools.appendChild(dlCard);

    var copy = ccButton(el, "exam__button", "Copy the post text");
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

    var again = ccButton(el, "exam__button exam__button--primary", "Sit another exam");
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
