/* DUPAVEN INCI overlap checker — client-side only.
   No network requests, no storage. User input is only ever inserted
   into the page via textContent, never as raw HTML. */
(function () {
  "use strict";

  // Conservative normalization: case, whitespace, trailing period,
  // a trailing percentage token, and a parenthetical alias keyed to the
  // primary name ("Aqua (Water)" -> "aqua"). Synonyms are NOT merged:
  // "aqua" and "water" stay distinct on purpose.
  function normalizeKey(raw) {
    var s = String(raw).trim().toLowerCase().replace(/\s+/g, " ");
    var paren = s.indexOf("(");
    if (paren > 0) {
      s = s.slice(0, paren).trim();
    } else if (paren === 0) {
      s = s.replace(/[()]/g, " ").replace(/\s+/g, " ").trim();
    }
    s = s.replace(/\s*\d+(?:\.\d+)?\s*%$/, "").trim();
    s = s.replace(/\.+$/, "").trim();
    return s;
  }

  // Parse a comma-separated INCI list, preserving label order.
  // Commas inside parentheses do not split an entry.
  // Returns [{key, display, position}] de-duplicated by key (first wins).
  function parseInci(text) {
    var parts = [];
    var depth = 0;
    var current = "";
    var input = String(text || "");
    for (var i = 0; i < input.length; i++) {
      var ch = input.charAt(i);
      if (ch === "(") depth++;
      if (ch === ")" && depth > 0) depth--;
      if (ch === "," && depth === 0) {
        parts.push(current);
        current = "";
      } else {
        current += ch;
      }
    }
    parts.push(current);

    var seen = {};
    var entries = [];
    parts.forEach(function (part) {
      var display = part.trim().replace(/\s+/g, " ");
      if (!display) return;
      var key = normalizeKey(display);
      if (!key || seen[key]) return;
      seen[key] = true;
      entries.push({ key: key, display: display, position: entries.length + 1 });
    });
    return entries;
  }

  function compareInci(textA, textB) {
    var a = parseInci(textA);
    var b = parseInci(textB);
    var inB = {};
    b.forEach(function (e) { inB[e.key] = e; });
    var inA = {};
    a.forEach(function (e) { inA[e.key] = e; });

    var shared = a.filter(function (e) { return inB[e.key]; });
    var onlyA = a.filter(function (e) { return !inB[e.key]; });
    var onlyB = b.filter(function (e) { return !inA[e.key]; });
    var union = a.length + b.length - shared.length;

    function pct(part, whole) {
      return whole === 0 ? 0 : Math.round((part / whole) * 1000) / 10;
    }

    // Position-aware fact, not a score: how many of each list's first
    // five entries are shared. Early positions generally carry more
    // weight than the tail (see the page's INCI-order note).
    var earlySharedA = a.slice(0, 5).filter(function (e) { return inB[e.key]; }).length;
    var earlySharedB = b.slice(0, 5).filter(function (e) { return inA[e.key]; }).length;

    return {
      countA: a.length,
      countB: b.length,
      shared: shared,
      onlyA: onlyA,
      onlyB: onlyB,
      overlapOfA: pct(shared.length, a.length),
      overlapOfB: pct(shared.length, b.length),
      jaccard: pct(shared.length, union),
      earlySharedA: earlySharedA,
      earlySharedB: earlySharedB
    };
  }

  // Exported for DOM-free testing only; harmless in the browser.
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { parseInci: parseInci, compareInci: compareInci, normalizeKey: normalizeKey };
  }
  if (typeof document === "undefined") return;

  var SAMPLE_A = "Aqua (Water), Glycerin, Niacinamide, Panthenol, Sodium Hyaluronate, Phenoxyethanol, Citric Acid";
  var SAMPLE_B = "Aqua, Glycerin, Niacinamide, Allantoin, Sodium Hyaluronate, Carbomer, Phenoxyethanol, Fragrance";

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function listBlock(title, entries, emptyText) {
    var wrap = el("div", "card");
    wrap.appendChild(el("h3", "", title + " (" + entries.length + ")"));
    if (!entries.length) {
      wrap.appendChild(el("p", "small", emptyText));
      return wrap;
    }
    var ul = el("ul", "inci-list");
    entries.forEach(function (e) {
      ul.appendChild(el("li", "", e.display));
    });
    wrap.appendChild(ul);
    return wrap;
  }

  function render(result) {
    var out = document.getElementById("inci-results");
    out.textContent = "";
    if (result.countA === 0 || result.countB === 0) {
      out.appendChild(el("p", "notice",
        "Paste a comma-separated ingredient list into both boxes, then compare. " +
        "One of the lists is currently empty."));
      return;
    }
    out.appendChild(el("h2", "", "Results"));
    var stats = el("div", "grid");
    [
      [result.overlapOfA + "%", "of Product A's " + result.countA + " ingredients are shared"],
      [result.overlapOfB + "%", "of Product B's " + result.countB + " ingredients are shared"],
      [result.jaccard + "%", "Jaccard similarity (shared ÷ all distinct ingredients)"],
      [result.shared.length + " shared", "Early-list sharing: " + result.earlySharedA + " of A's first 5 and " +
        result.earlySharedB + " of B's first 5 are shared"]
    ].forEach(function (pair) {
      var card = el("div", "card result");
      card.appendChild(el("div", "score", pair[0]));
      card.appendChild(el("p", "", pair[1]));
      stats.appendChild(card);
    });
    out.appendChild(stats);
    out.appendChild(el("p", "notice",
      "Position note: INCI lists are generally in descending order above 1%, while ingredients at 1% or " +
      "below may be listed in any order — so shared names near the front of both lists say more than shared " +
      "tail names, but position never reveals an exact percentage. Overlap is not efficacy, safety, or proof " +
      "the products are identical. No safe/unsafe verdict is given. Patch test a new product as its label directs."));
    var lists = el("div", "grid");
    lists.appendChild(listBlock("Shared ingredients", result.shared, "No shared ingredient names found. Check synonyms (e.g. Aqua vs Water) by eye — they are not merged automatically."));
    lists.appendChild(listBlock("Only in Product A", result.onlyA, "Nothing — every A ingredient also appears in B."));
    lists.appendChild(listBlock("Only in Product B", result.onlyB, "Nothing — every B ingredient also appears in A."));
    out.appendChild(lists);
  }

  function init() {
    var a = document.getElementById("inci-a");
    var b = document.getElementById("inci-b");
    if (!a || !b) return;
    document.getElementById("inci-compare").addEventListener("click", function () {
      render(compareInci(a.value, b.value));
    });
    document.getElementById("inci-example").addEventListener("click", function () {
      a.value = SAMPLE_A;
      b.value = SAMPLE_B;
      render(compareInci(a.value, b.value));
      var out = document.getElementById("inci-results");
      var note = el("p", "small", "Sample lists loaded — generic examples invented for demonstration, not real products.");
      out.insertBefore(note, out.firstChild);
    });
    document.getElementById("inci-clear").addEventListener("click", function () {
      a.value = "";
      b.value = "";
      document.getElementById("inci-results").textContent = "";
      a.focus();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
