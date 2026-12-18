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
  var mount = document.getElementById("deck");
  if (!mount) return;

  var CARDS = [], view = [], at = 0, tag = "all";

  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x !== undefined) n.textContent = x; return n; }

  // The same credit line the printed cards carry, inside the card border, so a
  // screenshot of one face still says who made it and where it came from.
  function credit(note) {
    var row = el("div", "flip__credit");

    var face = document.createElement("img");
    face.src = "../assets/avatar.jpg";
    face.alt = "";
    face.className = "flip__avatar";
    face.width = 28;
    face.height = 28;
    row.appendChild(face);

    var who = el("span", "flip__who");
    who.appendChild(el("strong", null, "Amey Thakur"));
    who.appendChild(el("span", null, "github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS"));
    row.appendChild(who);

    var right = el("span", "flip__brand");
    ["", "-dark"].forEach(function (v) {
      var mark = document.createElement("img");
      mark.src = "../assets/logos/anthropic-wordmark" + v + ".svg";
      mark.alt = v ? "" : "Anthropic";
      mark.className = "flip__wordmark " + (v ? "only-dark" : "only-light");
      right.appendChild(mark);
    });
    right.appendChild(el("span", "flip__note", note));
    row.appendChild(right);

    return row;
  }

  // One face, laid out exactly as the printed cards are: olive rule across the
  // top, kicker left and the Claude mark right, the text, then the credit.
  function face(side, kicker, text, hint, tags, tagline, note) {
    var f = el("div", "flip__face" + (side === "back" ? " flip__face--back" : ""));

    var head = el("div", "flip__head");
    head.appendChild(el("span", "flip__kicker", kicker));
    // The Claude symbol keeps its own coral in both color schemes; it is a
    // brand mark, not ink, so it is never inverted. The ivory copy exists only
    // for the coral header bar, where contrast demands it.
    var mark = el("span", "flip__mark");
    var symbol = document.createElement("img");
    symbol.src = "../assets/logos/claude-symbol.svg";
    symbol.alt = "Claude";
    mark.appendChild(symbol);
    head.appendChild(mark);
    f.appendChild(head);

    f.appendChild(el("p", "flip__text", text));
    f.appendChild(el("span", "flip__hint", hint));
    f.appendChild(el("span", "flip__tags", tags.join("  ·  ")));
    f.appendChild(el("span", "flip__tagline", tagline));
    f.appendChild(credit(note));
    return f;
  }

  function shuffle(a) {
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1)), t = a[i];
      a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function tags() {
    var seen = {};
    CARDS.forEach(function (c) { c.tags.forEach(function (t) { seen[t] = (seen[t] || 0) + 1; }); });
    return Object.keys(seen).sort();
  }

  function count(t) {
    return CARDS.filter(function (c) { return c.tags.indexOf(t) >= 0; }).length;
  }

  function load(next) {
    tag = next;
    view = shuffle(tag === "all" ? CARDS.slice() : CARDS.filter(function (c) { return c.tags.indexOf(tag) >= 0; }));
    at = 0;
    draw();
  }

  function draw() {
    mount.innerHTML = "";
    var card = view[at];
    var wrap = el("div", "quiz__card");

    wrap.appendChild(el("span", "quiz__label", "Study"));

    var pick = el("select", "quiz__select");
    pick.setAttribute("aria-label", "Which cards to study");
    pick.title = "Narrow the deck to one certification or one topic";
    var all = el("option", null, "Every card (" + CARDS.length + ")");
    all.value = "all";
    pick.appendChild(all);
    tags().forEach(function (t) {
      var o = el("option", null, t + " (" + count(t) + ")");
      o.value = t;
      pick.appendChild(o);
    });
    pick.value = tag;
    pick.addEventListener("change", function () { load(pick.value); });
    wrap.appendChild(pick);

    var meta = el("div", "quiz__meta");
    meta.appendChild(el("span", null, "Card " + (at + 1) + " of " + view.length));
    meta.appendChild(el("span", null, tag === "all" ? "Whole deck" : tag));
    wrap.appendChild(meta);

    var bar = el("div", "quiz__bar");
    var fill = el("div", "quiz__bar-fill");
    fill.style.width = Math.round(100 * (at + 1) / view.length) + "%";
    bar.appendChild(fill);
    wrap.appendChild(bar);

    var scene = el("div", "flip");
    var inner = el("div", "flip__inner");

    var front = face("front", "Question", card.front, "Tap the card, or press space, to turn it over",
                     card.tags, "One of " + CARDS.length + " cards, free for Anki, Quizlet, or RemNote",
                     "Front  ·  tap to flip");
    var back = face("back", "Answer", card.back, "Tap again to go back to the question",
                    card.tags, "Every fact, weight, rule, and term in the deck", "Back");

    inner.appendChild(front);
    inner.appendChild(back);
    scene.appendChild(inner);
    scene.setAttribute("role", "button");
    scene.setAttribute("tabindex", "0");
    scene.setAttribute("aria-label", "Flashcard. Activate to turn it over.");
    scene.title = "Click the card, or press space, to turn it over";
    scene.addEventListener("click", function () { inner.classList.toggle("is-turned"); });
    scene.addEventListener("keydown", function (e) {
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); scene.click(); }
    });
    wrap.appendChild(scene);

    var nav = el("div", "quiz__nav");
    function button(label, hint, primary, go) {
      var b = ccButton(el, "quiz__button" +
        (primary ? " quiz__button--primary" : ""), label);
      b.type = "button";
      b.title = hint;
      b.addEventListener("click", go);
      nav.appendChild(b);
    }
    button("Previous", "Go back one card, or press the left arrow key", false,
      function () { at = (at - 1 + view.length) % view.length; draw(); });
    button("Next card", "Go to the next card, or press the right arrow key", true,
      function () { at = (at + 1) % view.length; draw(); });
    button("Shuffle", "Reorder the whole deck and start again from the first card", false,
      function () { shuffle(view); at = 0; draw(); });
    wrap.appendChild(nav);

    mount.appendChild(wrap);
  }

  document.addEventListener("keydown", function (e) {
    if (!view.length || !mount.querySelector(".flip")) return;
    if (e.target.tagName === "SELECT" || e.target.tagName === "INPUT") return;
    if (e.key === "ArrowRight") { at = (at + 1) % view.length; draw(); }
    if (e.key === "ArrowLeft") { at = (at - 1 + view.length) % view.length; draw(); }
  });

  fetch("../assets/flashcards.json")
    .then(function (r) { return r.json(); })
    .then(function (d) { CARDS = d.cards; load("all"); })
    .catch(function () {
      mount.appendChild(el("p", null, "The deck could not be loaded. Every card is written out further down this page."));
    });
})();
