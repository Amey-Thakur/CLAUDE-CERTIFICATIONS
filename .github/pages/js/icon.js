(function () {
  "use strict";

  /* One icon helper for the buttons the practice engine, the simulator and
     the tracker build at run time.

     Those buttons are created in JavaScript, so they could not use the icon
     markup the static pages use. The symbols now live in the page template,
     so every page can reach them, and this puts one in a button without each
     script repeating the SVG plumbing.

     The icon is decorative: the label beside it already says what the button
     does, so it is hidden from assistive technology rather than described
     twice. */

  function icon(name) {
    var svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("class", "btn__icon");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("focusable", "false");
    var use = document.createElementNS("http://www.w3.org/2000/svg", "use");
    use.setAttribute("href", "#i-" + name);
    svg.appendChild(use);
    return svg;
  }

  /* Buttons are made from their visible label, so a label and its icon
     cannot drift apart in the way a positional list would. An unknown label
     gets no icon rather than a wrong one, and check_counts.py fails the
     build when a script grows a label that is not in here. */
  var ICONS = {
    "start": "start",
    "back": "back",
    "previous": "back",
    "next": "next",
    "new exam": "reset",
    "reset this exam": "reset",
    "discard it and start again": "reset",
    "resume the sitting": "start",
    "return to the exam": "back",
    "abandon this sitting": "close",
    "decline and leave": "close",
    "i accept. start the exam": "start",
    "check in": "check",
    "finish": "flag",
    "finish the exam": "flag",
    "submit": "check",
    "see the score report": "chart",
    "show the answer": "cards",
    "try again": "reset",
    "unflag": "flag",
    "flag for review": "flag",
    "next card": "next",
    "shuffle": "reset",
    "back to the paper": "back",
    "review all": "book",
    "submit the exam": "check",
    "sit another exam": "reset",
    "download the score report": "download",
    "download a card to share": "download",
    "copy the post text": "copy"
  };

  window.ccButton = function (el, className, label) {
    var button = el("button", className);
    var name = ICONS[String(label).trim().toLowerCase()];
    if (name) { button.appendChild(icon(name)); }
    button.appendChild(document.createTextNode(label));
    return button;
  };

  window.ccIconNames = ICONS;
})();
