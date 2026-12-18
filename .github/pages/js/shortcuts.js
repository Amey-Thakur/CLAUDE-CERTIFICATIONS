(function () {
  "use strict";

  /* Two small things for anyone who looks a little closer.

     The first is the exam code. Every paper has one, it is what you book
     under at Pearson VUE, and it is the only short handle Anthropic gives
     these five. Type one anywhere on the site and that exam's page opens.
     Nothing appears on screen while you type, so it stays out of the way of
     everyone who never tries it.

     The second is a note in the browser console, which is a reasonable place
     to leave one on a site about developer certifications.

     Both read the codes from the question bank the site already serves, so
     neither can name an exam this repository does not carry. */

  function config() {
    var el = document.getElementById("__config");
    if (!el) { return {}; }
    try { return JSON.parse(el.textContent); } catch (e) { return {}; }
  }

  var base = String(config().base || ".").replace(/\/+$/, "");

  function url(path) { return base + "/" + path; }

  function isTyping(target) {
    if (!target) { return false; }
    var tag = String(target.tagName || "").toLowerCase();
    return tag === "input" || tag === "textarea" || tag === "select" ||
      target.isContentEditable === true;
  }

  fetch(url("assets/question-bank.json")).then(function (r) {
    return r.json();
  }).then(function (bank) {
    var slugs = Object.keys(bank.exams);
    var codes = {};
    slugs.forEach(function (slug) {
      var code = bank.exams[slug].code;
      if (code) { codes[code.replace(/-/g, "").toLowerCase()] = slug; }
    });
    var keys = Object.keys(codes);
    if (!keys.length) { return; }
    console.log(
      "%cClaude Certifications%c\n" +
      bank.questions.length + " practice questions across " + slugs.length +
      " exams, with every published blueprint.\n" +
      "Type an exam code anywhere on this page to open it:  " +
      slugs.map(function (s) { return bank.exams[s].code; }).join("   ") +
      "\nhttps://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS",
      "font-weight:700", "font-weight:400"
    );

    /* The theme binds single keys of its own: p and n page backwards and
       forwards, f and s open search. Three of the five codes end in one of
       those, so typing CCAR-P moved to the previous page before this handler
       ever saw the P.

       So: listen in the capture phase, which runs before the theme's own
       listener, and keep only the longest tail of what has been typed that
       could still become a code. Once that tail is two characters, every
       code begins "cc", so a code is plainly being typed and the key is
       taken. A single stray c is left alone, and anything that cannot
       continue a code falls straight through. */
    function liveTail(buffer) {
      for (var i = 0; i < buffer.length; i++) {
        var tail = buffer.slice(i);
        for (var j = 0; j < keys.length; j++) {
          if (keys[j].indexOf(tail) === 0) { return tail; }
        }
      }
      return "";
    }

    var typed = "";
    var timer = null;

    document.addEventListener("keydown", function (event) {
      if (event.ctrlKey || event.metaKey || event.altKey) { return; }
      if (isTyping(event.target)) { return; }
      if (!/^[a-zA-Z]$/.test(event.key)) { typed = ""; return; }

      typed = liveTail(typed + event.key.toLowerCase());

      if (typed.length > 1) {
        event.preventDefault();
        event.stopPropagation();
      }
      if (timer) { clearTimeout(timer); }
      timer = setTimeout(function () { typed = ""; }, 1500);

      if (codes[typed]) {
        var slug = codes[typed];
        typed = "";
        window.location.href = url(slug + "/index.html");
      }
    }, true);

  }).catch(function () {
    /* The bank is the only source for the codes. Without it, nothing here
       runs, which is the right outcome: no hard-coded fallback list that
       could outlive an exam. */
  });
})();
