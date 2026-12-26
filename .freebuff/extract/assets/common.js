function _createForOfIteratorHelper(r, t) { var e = "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (!e) { if (Array.isArray(r) || (e = _unsupportedIterableToArray(r)) || t && r && "number" == typeof r.length) { e && (r = e); var _n = 0, F = function F() {}; return { s: F, n: function n() { return _n >= r.length ? { done: !0 } : { done: !1, value: r[_n++] }; }, e: function e(r) { throw r; }, f: F }; } throw new TypeError("Invalid attempt to iterate non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); } var o, a = !0, i = !1; return { s: function s() { e = e.call(r); }, n: function n() { var r = e.next(); return a = r.done, r; }, e: function e(r) { i = !0, o = r; }, f: function f() { try { if (!a) { var r = e.return; if (null != r && (r = r.call(e), Object(r) !== r)) throw TypeError("iterator result is not an object"); } } finally { if (i) throw o; } } }; }
function _toConsumableArray(r) { var a = _iterableToArray(r); return a === r ? _arrayLikeToArray(r) : a || _unsupportedIterableToArray(r) || _nonIterableSpread(); }
function _nonIterableSpread() { throw new TypeError("Invalid attempt to spread non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); }
function _iterableToArray(r) { var e = "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (Array.isArray(r) && (null == e || e === ("undefined" != typeof Symbol && [][Symbol.iterator]) || e === []["@@iterator"])) return r; if (null != e) { for (var t, o = [], a = e.call(r); !(t = a.next()).done;) o.push(t.value); return o; } }
function _slicedToArray(r, e) { return _iterableToArrayLimit(r, e) || _unsupportedIterableToArray(r, e) || _nonIterableRest(); }
function _nonIterableRest() { throw new TypeError("Invalid attempt to destructure non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); }
function _unsupportedIterableToArray(r, a) { if (r) { if ("string" == typeof r) return _arrayLikeToArray(r, a); var t = {}.toString.call(r).slice(8, -1); return "Object" === t && r.constructor && (t = r.constructor.name), "Map" === t || "Set" === t ? Array.from(r) : "Arguments" === t || /^(?:Ui|I)nt(?:8|16|32)(?:Clamped)?Array$/.test(t) ? _arrayLikeToArray(r, a) : void 0; } }
function _arrayLikeToArray(r, a) { (null == a || a > r.length) && (a = r.length); for (var e = 0, n = Array(a); e < a; e++) n[e] = r[e]; return n; }
function _iterableToArrayLimit(r, l) { var t = null == r ? null : "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (Array.isArray(r) && (null == t || t === ("undefined" != typeof Symbol && [][Symbol.iterator]) || t === []["@@iterator"])) return r; if (null != t) { var e, n, i, a, o = [], u = !0, f = !1; try { if (i = (t = t.call(r)).next, 0 === l) { if (Object(t) !== t) return; u = !1; } else for (; !(u = (e = i.call(t)).done) && (o.push(e.value), o.length !== l); u = !0); } catch (r) { f = !0, n = r; } finally { try { if (!u && null != (a = t.return) && (a = a.call(t), Object(a) !== a)) return; } finally { if (f) throw n; } } return o; } }
/* Shared helpers for the Mythology pages. No external dependencies. */
(function () {
  'use strict';

  var BASE_TITLE = document.title;
  var META = FINAL.meta;
  var ENTRIES = FINAL.entries;
  var BYKEY = new Map(ENTRIES.map(function (e) {
    return [e.key, e];
  }));
  var SRC = Object.fromEntries(META.sources.map(function (s) {
    return [s.key, s];
  }));
  var PHASES = META.phases;
  var TYPES = META.types;
  var RELS = LINKS.relations;
  var EDGES = LINKS.links;
  var NB = new Map(ENTRIES.map(function (e) {
    return [e.key, []];
  }));
  EDGES.forEach(function (_ref) {
    var _ref2 = _slicedToArray(_ref, 3),
      a = _ref2[0],
      b = _ref2[1],
      rel = _ref2[2];
    if (!NB.has(a) || !NB.has(b)) return;
    NB.get(a).push({
      key: b,
      rel: rel,
      dir: 1
    });
    NB.get(b).push({
      key: a,
      rel: rel,
      dir: -1
    });
  });
  var PHASE_RANK = Object.fromEntries(PHASES.map(function (p, i) {
    return [p.key, i];
  }));
  var TYPE_ORDER = TYPES.map(function (t) {
    return t.key;
  });
  var TYPE_NAME = Object.fromEntries(TYPES.map(function (t) {
    return [t.key, t.name];
  }));
  var PHASE_NAME = Object.fromEntries(PHASES.map(function (p) {
    return [p.key, p.name];
  }));
  var FAMILY_NAME = {
    family: 'Family & counterpart',
    conflict: 'Conflict',
    aid: 'Help & trickery',
    myth: 'Myths & places',
    groups: 'Groups',
    other: 'Other'
  };
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
      }[c];
    });
  }
  function norm(s) {
    return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  }
  function shape(type) {
    return '<span class="shape t-' + esc(type) + '" aria-hidden="true"></span>';
  }
  /* Greek name first, Roman name beside it: "Zeus (Jupiter)". Roman-only names stay plain. */
  function dispName(e) {
    if (!e) return '';
    var t = String(e.title == null ? '' : e.title);
    var rn = String(e.romanName == null ? '' : e.romanName).trim();
    if (!rn) return t;
    if (norm(t).indexOf(norm(rn)) !== -1) return t;
    return t + ' (' + rn + ')';
  }
  function otherNames(e) {
    var rn = norm(e.romanName || '');
    var t = norm(e.title || '');
    return (e.aka || []).filter(function (a) {
      var na = norm(a);
      return na && na !== rn && na !== t;
    });
  }
  function setDocTitle(e) {
    document.title = e ? dispName(e) + ' \u2014 ' + BASE_TITLE : BASE_TITLE;
  }
  function typeName(t) {
    return TYPE_NAME[t] || t;
  }
  function phaseName(t) {
    return PHASE_NAME[t] || t;
  }
  function globalOrder(e) {
    return PHASE_RANK[e.phase] * 100000 + e.order * 10 + e.id % 10;
  }
  function drawShape(ctx, type, x, y, r, fill, stroke, lw) {
    ctx.beginPath();
    if (type === 'god') {
      ctx.moveTo(x, y - r * 1.15);
      ctx.lineTo(x + r * 1.15, y);
      ctx.lineTo(x, y + r * 1.15);
      ctx.lineTo(x - r * 1.15, y);
      ctx.closePath();
    } else if (type === 'monster') {
      ctx.moveTo(x, y - r * 1.2);
      ctx.lineTo(x + r * 1.12, y + r * 0.95);
      ctx.lineTo(x - r * 1.12, y + r * 0.95);
      ctx.closePath();
    } else if (type === 'place') {
      ctx.rect(x - r * 0.9, y - r * 0.9, r * 1.8, r * 1.8);
    } else if (type === 'myth') {
      for (var i = 0; i < 6; i++) {
        var a = Math.PI / 3 * i;
        var px = x + r * 1.15 * Math.cos(a),
          py = y + r * 1.15 * Math.sin(a);
        i ? ctx.lineTo(px, py) : ctx.moveTo(px, py);
      }
      ctx.closePath();
    } else if (type === 'group') {
      ctx.arc(x, y, r, 0, Math.PI * 2);
    } else {
      ctx.arc(x, y, r * 0.95, 0, Math.PI * 2);
    }
    if (fill) {
      ctx.fillStyle = fill;
      ctx.fill();
    }
    if (stroke) {
      ctx.strokeStyle = stroke;
      ctx.lineWidth = lw || 1.5;
      ctx.stroke();
    }
  }
  function sourceChips(e) {
    var keys = Object.keys(e.src || {});
    return keys.map(function (k) {
      var s = SRC[k];
      if (!s) return '';
      var pages = e.src[k].join(', ');
      return '<span class="src-chip" title="' + esc(s.file) + '"><b>' + esc(s.short) + '</b> p. ' + esc(pages) + '</span>';
    }).join('');
  }
  function groupedLinks(key) {
    var groups = new Map();
    (NB.get(key) || []).forEach(function (n) {
      var r = RELS[n.rel] || {
        out: n.rel,
        in: n.rel
      };
      var label = n.dir === 1 ? r.out : r.in;
      if (!groups.has(label)) groups.set(label, []);
      groups.get(label).push(n.key);
    });
    return _toConsumableArray(groups.entries()).sort(function (a, b) {
      return b[1].length - a[1].length;
    });
  }
  /* Book detail from Morford and Lenardon, Classical Mythology (7th ed.): one paragraph per passage, each with chapter and pages. */
  function bookHTML(x) {
    var bd = x && x.bd;
    if (!bd || !bd.length) return '';
    return '<section class="book-detail"><h3 class="tag-label">From Morford and Lenardon, Classical Mythology, 7th ed.</h3><p class="small muted bd-note">Short passages from the book, each with its chapter and page.</p>' + bd.map(function (p) {
      var pages = p[1] === p[2] ? 'p. ' + p[1] : 'pp. ' + p[1] + '&ndash;' + p[2];
      return '<p class="bd-para">' + esc(p[3]) + ' <cite class="bd-cite">Morford and Lenardon, Classical Mythology, 7th ed., ch. ' + p[0] + ', ' + pages + '</cite></p>';
    }).join('') + '</section>';
  }
  function detailHTML(e) {
    var aus = (e.also || []).map(function (a) {
      var s = SRC[a[0]];
      return '<blockquote class="quote">' + esc(a[2]) + '<cite>' + esc(s ? s.short : a[0]) + ', p. ' + esc(a[1]) + '</cite></blockquote>';
    }).join('');
    var groups = groupedLinks(e.key).map(function (_ref3) {
      var _ref4 = _slicedToArray(_ref3, 2),
        label = _ref4[0],
        keys = _ref4[1];
      var rows = keys.map(function (k) {
        var n = BYKEY.get(k);
        if (!n) return '';
        return '<button type="button" class="link-row" data-goto="' + esc(k) + '">' + shape(n.type) + '<span class="lr-t">' + esc(dispName(n)) + '</span><span class="lr-r">' + esc(typeName(n.type)) + '</span></button>';
      }).join('');
      return '<section class="rel-group"><h3>' + esc(label) + ' <span class="count">' + keys.length + '</span></h3><div class="link-list">' + rows + '</div></section>';
    }).join('');
    return '<div class="grab" aria-hidden="true"></div>' + '<div class="detail-head"><div><div class="badges"><span class="badge ' + e.type + '">' + shape(e.type) + esc(typeName(e.type)) + '</span><span class="badge phase">' + esc(phaseName(e.phase)) + '</span>' + '</div>' + '<h2 id="detail-title">' + esc(dispName(e)) + '</h2></div>' + '<button type="button" class="icon-btn close-x" data-close aria-label="Close details">&times;</button></div>' + (e.tag ? '<p class="tagline">' + esc(e.tag) + '</p>' : '') + (otherNames(e).length ? '<p class="small muted">Also called: ' + esc(otherNames(e).join(', ')) + '</p>' : '') + '<div class="study-note"><p class="desc">' + esc(e.desc) + '</p>' + (aus ? '<h3 class="tag-label" style="margin:14px 0 2px">More detail from the notes</h3>' + aus : '') + '</div>' + '<p class="small muted notes-off-hint">Study notes are hidden. Use the Study notes button to show them.</p>' + bookHTML(e) + (e.domain ? '<p class="small"><span class="tag-label">Domain</span> ' + esc(e.domain) + '</p>' : '') + (e.group ? '<p class="small"><span class="tag-label">Group</span> ' + esc(e.group) + '</p>' : '') + groups + '<section class="rel-group"><h3>Sources <span class="count">' + Object.values(e.src).reduce(function (a, b) {
      return a + b.length;
    }, 0) + ' pages</span></h3><div class="src-list">' + sourceChips(e) + '</div></section>' + '<div class="detail-nav"><button type="button" class="btn small ghost" data-close>Close</button></div>';
  }
  /* Panels push their own hooks here, so one page can hold several detail panels (cast web, timeline). */
  var closeHooks = [],
    detailHooks = [];
  function wireDetail(container, onGoto) {
    container.addEventListener('click', function (ev) {
      var goto = ev.target.closest('[data-goto]');
      if (goto) {
        onGoto(goto.getAttribute('data-goto'));
        return;
      }
      if (ev.target.closest('[data-close]')) {
        container.classList.remove('open');
        setDocTitle(null);
        closeHooks.forEach(function (fn) {
          fn(container);
        });
        return;
      }
    });
    container.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') {
        var c = container.querySelector('[data-close]');
        if (c) c.click();
      }
    });
  }
  function renderDetail(container, key) {
    var e = BYKEY.get(key);
    if (!e) return;
    container.innerHTML = detailHTML(e);
    setDocTitle(e);
    container.scrollTop = 0;
    detailHooks.forEach(function (fn) {
      fn(container, e);
    });
  }
  function makeSearch(input, box, onPick) {
    var items = [],
      sel = -1;
    function close() {
      box.innerHTML = '';
      box.hidden = true;
      sel = -1;
    }
    function render() {
      if (!items.length) {
        box.hidden = true;
        return;
      }
      box.hidden = false;
      box.innerHTML = items.map(function (e, i) {
        return '<button type="button" role="option" aria-selected="' + (i === sel) + '" data-k="' + esc(e.key) + '">' + shape(e.type) + '<span class="s-t">' + esc(dispName(e)) + '</span><span class="s-m">' + esc(typeName(e.type)) + ' &middot; ' + esc(phaseName(e.phase)) + '</span></button>';
      }).join('');
    }
    function find(q) {
      var nq = norm(q).trim();
      if (!nq) {
        items = [];
        close();
        return;
      }
      var starts = [],
        has = [];
      var _iterator = _createForOfIteratorHelper(ENTRIES),
        _step;
      try {
        for (_iterator.s(); !(_step = _iterator.n()).done;) {
          var e = _step.value;
          var t = norm(e.title),
            k = norm(e.key.replace(/-/g, ' '));
          var rn = norm(e.romanName || '');
          var ak = (e.aka || []).map(norm);
          if (t.startsWith(nq) || k.startsWith(nq) || rn.startsWith(nq)) starts.push(e);else if (t.includes(nq) || k.includes(nq) || (rn && rn.includes(nq)) || ak.some(function (a) {
            return a.includes(nq);
          })) has.push(e);
          if (starts.length + has.length > 60) break;
        }
      } catch (err) {
        _iterator.e(err);
      } finally {
        _iterator.f();
      }
      items = starts.concat(has).slice(0, 12);
      sel = 0;
      render();
    }
    input.addEventListener('input', function () {
      return find(input.value);
    });
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowDown') {
        ev.preventDefault();
        if (items.length) {
          sel = (sel + 1) % items.length;
          render();
        }
      } else if (ev.key === 'ArrowUp') {
        ev.preventDefault();
        if (items.length) {
          sel = (sel - 1 + items.length) % items.length;
          render();
        }
      } else if (ev.key === 'Enter') {
        ev.preventDefault();
        var it = items[sel];
        if (it) {
          close();
          onPick(it.key);
        }
      } else if (ev.key === 'Escape') {
        close();
      }
    });
    box.addEventListener('mousedown', function (ev) {
      ev.preventDefault();
    });
    box.addEventListener('click', function (ev) {
      var b = ev.target.closest('button[data-k]');
      if (b) {
        close();
        onPick(b.getAttribute('data-k'));
      }
    });
    input.addEventListener('blur', function () {
      return setTimeout(close, 120);
    });
    return {
      close: close,
      find: find
    };
  }
  function debounce(fn, ms) {
    var t;
    return function () {
      clearTimeout(t);
      var a = arguments;
      t = setTimeout(function () {
        return fn.apply(null, a);
      }, ms || 120);
    };
  }

  /* ---- study notes: show or hide note text on both pages (saved in localStorage) ---- */
  var NOTES_KEY = 'myth-notes-v1';
  function notesOn() {
    try {
      return localStorage.getItem(NOTES_KEY) !== '0';
    } catch (e) {
      return true;
    }
  }
  function applyNotes() {
    var on = notesOn();
    document.body.classList.toggle('notes-hidden', !on);
    var b = document.getElementById('notesToggle');
    if (b) {
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.title = on ? 'Hide study notes' : 'Show study notes';
    }
    return on;
  }
  function wireNotes() {
    var b = document.getElementById('notesToggle');
    if (b) b.addEventListener('click', function () {
      try {
        localStorage.setItem(NOTES_KEY, notesOn() ? '0' : '1');
      } catch (e) {}
      applyNotes();
    });
    applyNotes();
  }
  window.MYTH = {
    META: META,
    ENTRIES: ENTRIES,
    BYKEY: BYKEY,
    SRC: SRC,
    PHASES: PHASES,
    TYPES: TYPES,
    RELS: RELS,
    EDGES: EDGES,
    NB: NB,
    PHASE_RANK: PHASE_RANK,
    TYPE_ORDER: TYPE_ORDER,
    TYPE_NAME: TYPE_NAME,
    PHASE_NAME: PHASE_NAME,
    FAMILY_NAME: FAMILY_NAME,
    esc: esc,
    norm: norm,
    shape: shape,
    typeName: typeName,
    phaseName: phaseName,
    dispName: dispName,
    otherNames: otherNames,
    setDocTitle: setDocTitle,
    globalOrder: globalOrder,
    drawShape: drawShape,
    sourceChips: sourceChips,
    groupedLinks: groupedLinks,
    detailHTML: detailHTML,
    bookHTML: bookHTML,
    renderDetail: renderDetail,
    wireDetail: wireDetail,
    makeSearch: makeSearch,
    debounce: debounce,
    closeHooks: closeHooks,
    detailHooks: detailHooks,
    notesOn: notesOn,
    applyNotes: applyNotes,
    wireNotes: wireNotes
  };
})();