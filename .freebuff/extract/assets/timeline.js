function _callSpread(a, e, l) { return a.apply(e, l); }
function _slicedToArray(r, e) { return _iterableToArrayLimit(r, e) || _unsupportedIterableToArray(r, e) || _nonIterableRest(); }
function _nonIterableRest() { throw new TypeError("Invalid attempt to destructure non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); }
function _iterableToArrayLimit(r, l) { var t = null == r ? null : "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (Array.isArray(r) && (null == t || t === ("undefined" != typeof Symbol && [][Symbol.iterator]) || t === []["@@iterator"])) return r; if (null != t) { var e, n, i, a, o = [], u = !0, f = !1; try { if (i = (t = t.call(r)).next, 0 === l) { if (Object(t) !== t) return; u = !1; } else for (; !(u = (e = i.call(t)).done) && (o.push(e.value), o.length !== l); u = !0); } catch (r) { f = !0, n = r; } finally { try { if (!u && null != (a = t.return) && (a = a.call(t), Object(a) !== a)) return; } finally { if (f) throw n; } } return o; } }
function _createForOfIteratorHelper(r, t) { var e = "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (!e) { if (Array.isArray(r) || (e = _unsupportedIterableToArray(r)) || t && r && "number" == typeof r.length) { e && (r = e); var _n = 0, F = function F() {}; return { s: F, n: function n() { return _n >= r.length ? { done: !0 } : { done: !1, value: r[_n++] }; }, e: function e(r) { throw r; }, f: F }; } throw new TypeError("Invalid attempt to iterate non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); } var o, a = !0, i = !1; return { s: function s() { e = e.call(r); }, n: function n() { var r = e.next(); return a = r.done, r; }, e: function e(r) { i = !0, o = r; }, f: function f() { try { if (!a) { var r = e.return; if (null != r && (r = r.call(e), Object(r) !== r)) throw TypeError("iterator result is not an object"); } } finally { if (i) throw o; } } }; }
function _toConsumableArray(r) { var a = _iterableToArray(r); return a === r ? _arrayLikeToArray(r) : a || _unsupportedIterableToArray(r) || _nonIterableSpread(); }
function _nonIterableSpread() { throw new TypeError("Invalid attempt to spread non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); }
function _unsupportedIterableToArray(r, a) { if (r) { if ("string" == typeof r) return _arrayLikeToArray(r, a); var t = {}.toString.call(r).slice(8, -1); return "Object" === t && r.constructor && (t = r.constructor.name), "Map" === t || "Set" === t ? Array.from(r) : "Arguments" === t || /^(?:Ui|I)nt(?:8|16|32)(?:Clamped)?Array$/.test(t) ? _arrayLikeToArray(r, a) : void 0; } }
function _iterableToArray(r) { var e = "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (Array.isArray(r) && (null == e || e === ("undefined" != typeof Symbol && [][Symbol.iterator]) || e === []["@@iterator"])) return r; if (null != e) { for (var t, o = [], a = e.call(r); !(t = a.next()).done;) o.push(t.value); return o; } }
function _arrayLikeToArray(r, a) { (null == a || a > r.length) && (a = r.length); for (var e = 0, n = Array(a); e < a; e++) n[e] = r[e]; return n; }
/* the myth web: the timeline, genealogy and connections views (part of mythology-web.html). Seven views over the same data. */
(function () {
  'use strict';

  var M = window.MYTH;
  var ENTRIES = M.ENTRIES,
    BYKEY = M.BYKEY,
    RELS = M.RELS,
    EDGES = M.EDGES,
    NB = M.NB,
    PHASES = M.PHASES,
    TYPE_ORDER = M.TYPE_ORDER,
    esc = M.esc,
    norm = M.norm,
    drawShape = M.drawShape,
    shape = M.shape;
  var TYPE_COLOR = {
    god: '#f0c05a',
    hero: '#e57a52',
    monster: '#e06a86',
    place: '#62b3d6',
    myth: '#7cc6a6',
    group: '#a9b8e8'
  };
  var FAM_COLOR = {
    family: '#e4b65b',
    conflict: '#e06a86',
    aid: '#7cc6a6',
    myth: '#62b3d6',
    groups: '#a9b8e8',
    other: '#93a7b8'
  };
  var CLAIM = {
    god: 'Gods, goddesses, and divine powers, Greek and Roman, with counterparts linked where the notes give them.',
    hero: 'Heroes, mortals, kings, queens, and named figures of legend.',
    monster: 'Monsters, creatures, and dangerous beings.',
    place: 'Cities, regions, mountains, rivers, islands, and realms.',
    myth: 'Myths, events, wars, quests, journeys, and episodes from the sources.',
    group: 'Groups and companies: Olympians, Titans, Muses, Nymphs, Argonauts, and more.'
  };
  var $ = function $(id) {
    return document.getElementById(id);
  };
  var clamp = function clamp(v, a, b) {
    return Math.max(a, Math.min(b, v));
  };
  var DEG = new Map(ENTRIES.map(function (e) {
    return [e.key, (NB.get(e.key) || []).length];
  }));
  var SORTED = ENTRIES.slice().sort(function (a, b) {
    return M.globalOrder(a) - M.globalOrder(b);
  });
  function hash(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return (h >>> 0) % 10007 / 10007;
  }
  function byDeg(keys) {
    return keys.slice().sort(function (a, b) {
      return (DEG.get(b) || 0) - (DEG.get(a) || 0);
    });
  }
  function entryBtn(key, cls) {
    var e = BYKEY.get(key);
    if (!e) return '';
    return '<button type="button" class="' + (cls || 'mchip') + '" data-entry="' + esc(key) + '">' + shape(e.type) + esc(M.dispName(e)) + '</button>';
  }

  /* ---- shared drawer ---- */
  var drawer = $('tlDrawer'),
    backdrop = $('tlBackdrop');
  var lastFocus = null;
  function openEntry(key) {
    if (!BYKEY.has(key)) return;
    if (!drawer.classList.contains('open')) lastFocus = document.activeElement;
    M.renderDetail(drawer, key);
    drawer.classList.add('open');
    drawer.setAttribute('aria-hidden', 'false');
    backdrop.hidden = false;
    var c = drawer.querySelector('[data-close]');
    if (c) c.focus({
      preventScroll: true
    });
    if (state.view === 'axis') {
      axis.sel = key;
      requestAxisDraw();
    }
    if (state.view === 'connections') highlightConn(key);
  }
  function closeEntry() {
    drawer.classList.remove('open');
    drawer.setAttribute('aria-hidden', 'true');
    backdrop.hidden = true;
    M.setDocTitle(null);
    if (document.body.getAttribute('data-view') === 'timeline') document.title = 'Timeline \u2014 ' + M.META.title;
    if (lastFocus && lastFocus.focus) {
      try {
        lastFocus.focus({
          preventScroll: true
        });
      } catch (e) {}
    }
    if (state.view === 'axis' && axis.sel) {
      axis.sel = null;
      requestAxisDraw();
    }
  }
  M.closeHooks.push(function (container) {
    if (container === drawer) closeEntry();
  });
  M.detailHooks.push(function (container, e) {
    if (container !== drawer) return;
    var head = container.querySelector('.detail-head');
    if (!head) return;
    var act = document.createElement('div');
    act.className = 'detail-actions';
    act.innerHTML = (e.type === 'myth' ? '<a class="btn small primary" href="#m=' + encodeURIComponent(e.key) + '">Read the story &rarr;</a>' : '<a class="btn small" href="#f=' + encodeURIComponent(e.key) + '">Open figure page &rarr;</a>') + '<a class="btn small ghost" href="#e=' + encodeURIComponent(e.key) + '">Open in the cast web &rarr;</a>';
    head.insertAdjacentElement('afterend', act);
  });
  backdrop.addEventListener('click', closeEntry);
  M.wireDetail(drawer, function (key) {
    return openEntry(key);
  });
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-entry]');
    if (b && !ev.target.closest('#tlDrawer')) {
      ev.preventDefault();
      openEntry(b.getAttribute('data-entry'));
    }
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && drawer.classList.contains('open')) {
      ev.preventDefault();
      closeEntry();
    }
  });

  /* ---- tabs / router ---- */
  var state = {
    view: 'axis'
  };
  var VIEWS = ['axis', 'list', 'phases', 'genealogy', 'groups', 'types', 'connections'];
  var rendered = {};
  var RENDER = {};
  function activate(name) {
    if (!VIEWS.includes(name)) name = 'axis';
    state.view = name;
    document.querySelectorAll('.tab').forEach(function (t) {
      var on = t.getAttribute('data-view') === name;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    document.querySelectorAll('#viewTimeline .view').forEach(function (v) {
      return v.classList.toggle('active', v.id === 'view-' + name);
    });
    if (!rendered[name]) {
      rendered[name] = true;
      RENDER[name]();
    } else if (name === 'axis') {
      aResize();
      if (pendingJump != null) {
        var pi = pendingJump;
        pendingJump = null;
        aJump(pi);
      } else requestAxisDraw();
    }
    refreshPrint();
  }
  var TL_HASH = '#timeline';
  function tabHash(v) {
    return TL_HASH + '=' + v;
  }
  document.querySelector('#viewTimeline .tabs').addEventListener('click', function (ev) {
    var t = ev.target.closest('.tab');
    if (!t) return;
    var v = t.getAttribute('data-view');
    if (location.hash !== tabHash(v)) location.hash = tabHash(v);else activate(v);
  });
  document.querySelector('#viewTimeline .tabs').addEventListener('keydown', function (ev) {
    if (ev.key !== 'ArrowRight' && ev.key !== 'ArrowLeft' && ev.key !== 'Home' && ev.key !== 'End') return;
    var tabs = _toConsumableArray(document.querySelectorAll('#viewTimeline .tab'));
    var i = tabs.indexOf(document.activeElement);
    if (i < 0) return;
    ev.preventDefault();
    var j = ev.key === 'ArrowRight' ? (i + 1) % tabs.length : ev.key === 'ArrowLeft' ? (i - 1 + tabs.length) % tabs.length : ev.key === 'Home' ? 0 : tabs.length - 1;
    tabs[j].focus();
    var v = tabs[j].getAttribute('data-view');
    if (location.hash !== tabHash(v)) location.hash = tabHash(v);else activate(v);
  });
  $('printViewBtn').addEventListener('click', function () {
    refreshPrint();
    window.print();
  });
  window.addEventListener('beforeprint', function () {
    if (document.body.getAttribute('data-view') === 'timeline') refreshPrint();
  });

  /* ============ VIEW 1: AXIS ============ */
  var AX = {
    PW: 1500,
    LH: 84,
    TOP: 62,
    RAIL: 106
  };
  var LANE_LABEL = {
    god: 'GODS',
    hero: 'HEROES',
    monster: 'MONSTERS',
    place: 'PLACES',
    myth: 'MYTHS',
    group: 'GROUPS'
  };
  var AX_W = PHASES.length * AX.PW,
    AX_H = AX.TOP + TYPE_ORDER.length * AX.LH + 14;
  var LANE = Object.fromEntries(TYPE_ORDER.map(function (t, i) {
    return [t, i];
  }));
  var AX_POS = new Map();
  PHASES.forEach(function (ph, pi) {
    var list = SORTED.filter(function (e) {
      return e.phase === ph.key;
    });
    var laneCount = {};
    list.forEach(function (e) {
      laneCount[e.type] = (laneCount[e.type] || 0) + 1;
    });
    var seen = {};
    list.forEach(function (e, i) {
      seen[e.type] = seen[e.type] || 0;
      var li = seen[e.type]++;
      var fx = (i + 0.5) / list.length;
      var fy = laneCount[e.type] > 1 ? (li + 0.5) / laneCount[e.type] : 0.5;
      var x = pi * AX.PW + 26 + fx * (AX.PW - 52) + (hash(e.key + 'x') - 0.5) * Math.min(26, AX.PW / Math.max(list.length, 10) * 0.8);
      var y = AX.TOP + LANE[e.type] * AX.LH + 22 + fy * (AX.LH - 44) + (hash(e.key + 'y') - 0.5) * 8;
      AX_POS.set(e.key, {
        x: x,
        y: y
      });
    });
  });
  var AX_RAD = new Map(ENTRIES.map(function (e) {
    return [e.key, 2.6 + 8.2 * Math.pow(clamp((e.imp == null ? 10 : e.imp) / 100, 0, 1), 0.85)];
  }));
  // Phase-local importance order, so each phase can show its own key names when zoomed to one phase.
  var AX_LOCAL = new Map();
  PHASES.forEach(function (ph) {
    SORTED.filter(function (e) {
      return e.phase === ph.key;
    }).sort(function (a, b) {
      return (a.rank || 9999) - (b.rank || 9999);
    }).forEach(function (e, i) {
      return AX_LOCAL.set(e.key, i + 1);
    });
  });
  var axis = {
    types: new Set(TYPE_ORDER),
    cam: {
      k: 1,
      x: 0,
      y: 0
    },
    W: 0,
    H: 0,
    dpr: 1,
    needDraw: false,
    sel: null,
    hover: null,
    phase: 0,
    labels: [],
    labelRects: []
  };
  var aCanvas = null,
    aCtx = null,
    aVis = new Set();
  function aVisible(e) {
    return axis.types.has(e.type);
  }
  function aRefreshVis() {
    aVis = new Set();
    var _iterator = _createForOfIteratorHelper(SORTED),
      _step;
    try {
      for (_iterator.s(); !(_step = _iterator.n()).done;) {
        var e = _step.value;
        if (aVisible(e)) aVis.add(e.key);
      }
    } catch (err) {
      _iterator.e(err);
    } finally {
      _iterator.f();
    }
    $('axisStat').innerHTML = '<b>' + aVis.size + '</b> of ' + ENTRIES.length + ' entries shown';
    requestAxisDraw();
    refreshPrint();
  }
  function aBaseK() {
    return Math.min(axis.W / 1650, axis.H / AX_H) * 0.94;
  }
  // Fit all six phases to the right of the fixed lane rail, so phase 1 is not hidden under it.
  function aFitAllK() {
    return Math.min(Math.max(160, axis.W - AX.RAIL - 12) / AX_W, (axis.H - 8) / AX_H) * 0.96;
  }
  function aFitAll() {
    var c = axis.cam,
      availW = Math.max(160, axis.W - AX.RAIL - 12);
    c.k = aFitAllK();
    c.x = -(AX.RAIL + 6 + (availW - AX_W * c.k) / 2) / c.k;
    c.y = (AX_H - axis.H / c.k) / 2;
    var pct = Math.round(c.k / aBaseK() * 100);
    $('axisZoom').value = clamp(pct, 10, 480);
    $('axisZoomLabel').textContent = pct + '%';
    requestAxisDraw();
  }
  function aJump(pi, k) {
    var fit = aBaseK();
    axis.cam.k = k || fit;
    var phaseX = pi * AX.PW;
    var viewH = axis.H / axis.cam.k;
    axis.cam.x = phaseX - AX.RAIL / axis.cam.k;
    axis.cam.y = AX_H / 2 - viewH / 2;
    axis.phase = pi;
    document.querySelectorAll('#axisRail button').forEach(function (b, i) {
      return b.setAttribute('aria-current', i === pi ? 'true' : 'false');
    });
    $('axisZoom').value = clamp(Math.round(axis.cam.k / fit * 100), 10, 480);
    $('axisZoomLabel').textContent = Math.round(axis.cam.k / fit * 100) + '%';
    requestAxisDraw();
  }
  function aZoom(factor) {
    var c = axis.cam,
      k2 = clamp(c.k * factor, aFitAllK(), 6);
    var cx = c.x + axis.W / 2 / c.k,
      cy = c.y + axis.H / 2 / c.k;
    c.k = k2;
    c.x = cx - axis.W / 2 / k2;
    c.y = cy - axis.H / 2 / k2;
    var pct = Math.round(k2 / aBaseK() * 100);
    $('axisZoom').value = clamp(pct, 10, 480);
    $('axisZoomLabel').textContent = pct + '%';
    requestAxisDraw();
  }
  function requestAxisDraw() {
    if (!aCtx || axis.needDraw) return;
    axis.needDraw = true;
    requestAnimationFrame(function () {
      axis.needDraw = false;
      aDraw();
    });
  }
  function aResize() {
    if (!aCanvas) return;
    var r = aCanvas.getBoundingClientRect();
    axis.dpr = Math.min(window.devicePixelRatio || 1, 2);
    axis.W = Math.max(r.width, 100);
    axis.H = Math.max(r.height, 100);
    aCanvas.width = Math.round(axis.W * axis.dpr);
    aCanvas.height = Math.round(axis.H * axis.dpr);
    requestAxisDraw();
  }
  // Label budget by zoom level. global = top names overall, local = top names in this phase,
  // visTop = top names inside the view, typeTop = the leading name of each type.
  function aLabelBudget() {
    var rel = axis.cam.k / aBaseK();
    if (rel < 0.7) return {
      global: 12,
      local: 0,
      visTop: 0,
      typeTop: 1
    }; // whole axis: major names only
    if (rel < 1.35) return {
      global: 12,
      local: 9,
      visTop: 12,
      typeTop: 1
    }; // one phase: add its key names
    // zoomed in further: more names appear, led by the most important entries inside the view
    return {
      global: 12,
      local: Math.round(9 * Math.pow(rel / 1.35, 1.7)),
      visTop: Math.round(8 + 9 * (rel - 0.7)),
      typeTop: 1
    };
  }
  // The only names allowed to carry a label at the whole-axis view: top 12 overall plus the top name of each type.
  function aWholeAxisAllowed() {
    var b = aLabelBudget(),
      out = new Set(),
      best = {};
    var _iterator2 = _createForOfIteratorHelper(SORTED),
      _step2;
    try {
      for (_iterator2.s(); !(_step2 = _iterator2.n()).done;) {
        var e = _step2.value;
        if ((e.rank || 9999) <= b.global) out.add(e.key);
      }
    } catch (err) {
      _iterator2.e(err);
    } finally {
      _iterator2.f();
    }
    var _iterator3 = _createForOfIteratorHelper(SORTED),
      _step3;
    try {
      for (_iterator3.s(); !(_step3 = _iterator3.n()).done;) {
        var _e = _step3.value;
        if (!best[_e.type] || (_e.rank || 9999) < (best[_e.type].rank || 9999)) best[_e.type] = _e;
      }
    } catch (err) {
      _iterator3.e(err);
    } finally {
      _iterator3.f();
    }
    var _iterator4 = _createForOfIteratorHelper(TYPE_ORDER),
      _step4;
    try {
      for (_iterator4.s(); !(_step4 = _iterator4.n()).done;) {
        var t = _step4.value;
        if (best[t]) out.add(best[t].key);
      }
    } catch (err) {
      _iterator4.e(err);
    } finally {
      _iterator4.f();
    }
    return out;
  }
  function aTryLabel(ctx, e, x, y, r, isBig, color, alpha, placed, W, H, mustPlace) {
    ctx.save();
    ctx.font = (isBig ? '600 13px ' : '600 12px ') + 'Candara, "Segoe UI", sans-serif';
    var nm = M.dispName(e),
      tw = ctx.measureText(nm).width,
      minX = AX.RAIL + 4,
      maxX = W - 4,
      minY = 50,
      maxY = H - 2;
    function tryAt(px, py) {
      var rect = {
        x: px - 3,
        y: py - 8,
        w: tw + 6,
        h: 15
      };
      if (rect.x < minX || rect.x + rect.w > maxX || rect.y < minY || rect.y + rect.h > maxY) return false;
      for (var i = 0; i < placed.length; i++) {
        var q = placed[i];
        if (rect.x < q.x + q.w && rect.x + rect.w > q.x && rect.y < q.y + q.h && rect.y + rect.h > q.y) return false;
      }
      placed.push(rect);
      return true;
    }
    var offs = [[r + 6, -r - 3], [r + 6, r + 5], [-r - 6 - tw, -r - 3], [-r - 6 - tw, r + 5], [-tw / 2, -r - 13], [-tw / 2, r + 9], [r + 13, -r - 17], [r + 13, r + 16], [-r - 13 - tw, -r - 17], [-r - 13 - tw, r + 16], [-tw / 2, -r - 29], [-tw / 2, r + 24]];
    var tx = null,
      ty = null;
    for (var i = 0; i < offs.length; i++) {
      var px = x + offs[i][0],
        py = y + offs[i][1];
      if (tryAt(px, py)) {
        tx = px;
        ty = py;
        break;
      }
    }
    if (tx === null && mustPlace) {
      // Selected entry only: widen the search on rings around the node. Still never overlaps another label.
      for (var _i = 0, _arr = [r + 22, r + 34, r + 48, r + 64]; _i < _arr.length; _i++) {
        var rad = _arr[_i];
        for (var ai = 0; ai < 12 && tx === null; ai++) {
          var a = ai * Math.PI / 6,
            _px = x + Math.cos(a) * (rad + tw / 2),
            _py = y + Math.sin(a) * rad;
          if (tryAt(_px, _py)) {
            tx = _px;
            ty = _py;
          }
        }
        if (tx !== null) break;
      }
    }
    if (tx === null) {
      ctx.restore();
      return false;
    }
    ctx.globalAlpha = alpha;
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    ctx.lineWidth = 3;
    ctx.strokeStyle = 'rgba(7,17,27,0.94)';
    ctx.strokeText(nm, tx, ty);
    ctx.fillStyle = color;
    ctx.fillText(nm, tx, ty);
    ctx.restore();
    return true;
  }
  function aDraw() {
    var ctx = aCtx;
    if (!ctx) return;
    var c = axis.cam,
      k = c.k,
      W = axis.W,
      H = axis.H;
    var sx = function sx(x) {
        return (x - c.x) * k;
      },
      sy = function sy(y) {
        return (y - c.y) * k;
      };
    ctx.setTransform(axis.dpr, 0, 0, axis.dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    // phase bands
    PHASES.forEach(function (ph, i) {
      var x0 = sx(i * AX.PW),
        x1 = sx((i + 1) * AX.PW);
      ctx.fillStyle = i % 2 ? 'rgba(22,49,73,0.30)' : 'rgba(10,25,40,0.16)';
      ctx.fillRect(Math.max(0, x0), 0, Math.min(W, x1) - Math.max(0, x0), H);
      if (x1 > 0 && x0 < W) {
        ctx.strokeStyle = 'rgba(228,182,91,0.3)';
        ctx.lineWidth = 1;
        ctx.setLineDash([4, 6]);
        ctx.beginPath();
        ctx.moveTo(Math.round(x0) + 0.5, 0);
        ctx.lineTo(Math.round(x0) + 0.5, H);
        ctx.stroke();
        ctx.setLineDash([]);
      }
    });
    // lanes
    TYPE_ORDER.forEach(function (t, i) {
      var y0 = sy(AX.TOP + i * AX.LH),
        y1 = sy(AX.TOP + (i + 1) * AX.LH);
      if (y1 < 0 || y0 > H) return;
      ctx.strokeStyle = 'rgba(126,168,200,0.13)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(0, Math.round(y0) + 0.5);
      ctx.lineTo(W, Math.round(y0) + 0.5);
      ctx.stroke();
    });
    // selected-node links
    var sel = axis.sel && aVis.has(axis.sel) ? axis.sel : null;
    var nbs = new Set();
    if (sel) {
      var p1 = AX_POS.get(sel);
      var _iterator5 = _createForOfIteratorHelper(NB.get(sel) || []),
        _step5;
      try {
        for (_iterator5.s(); !(_step5 = _iterator5.n()).done;) {
          var n = _step5.value;
          if (!aVis.has(n.key)) continue;
          nbs.add(n.key);
          var p2 = AX_POS.get(n.key);
          var info = RELS[n.rel] || {
            family: 'other'
          };
          ctx.globalAlpha = 0.85;
          ctx.strokeStyle = FAM_COLOR[info.family] || '#93a7b8';
          ctx.lineWidth = clamp(1 + k * 0.35, 1, 2.4);
          ctx.beginPath();
          ctx.moveTo(sx(p1.x), sy(p1.y));
          ctx.lineTo(sx(p2.x), sy(p2.y));
          ctx.stroke();
        }
      } catch (err) {
        _iterator5.e(err);
      } finally {
        _iterator5.f();
      }
      ctx.globalAlpha = 1;
    }
    // nodes, sized by importance, and label candidates
    var shapes = k >= 0.85,
      rS = clamp(0.72 + k * 0.34, 0.72, 1.42);
    var budget = aLabelBudget(),
      visList = [],
      placed = [],
      labels = [];
    var _iterator6 = _createForOfIteratorHelper(SORTED),
      _step6;
    try {
      for (_iterator6.s(); !(_step6 = _iterator6.n()).done;) {
        var e = _step6.value;
        if (!aVis.has(e.key)) continue;
        var p = AX_POS.get(e.key);
        var x = sx(p.x),
          y = sy(p.y);
        if (x < -14 || x > W + 14 || y < 46 || y > H + 14) continue;
        var isSel = e.key === sel,
          isNb = nbs.has(e.key),
          isHov = e.key === axis.hover;
        var r = (AX_RAD.get(e.key) || 3) * rS;
        if (isHov) r += 1.5;
        var alpha = 1;
        if (sel && !isSel && !isNb) alpha = 0.24;
        ctx.globalAlpha = alpha;
        var col = TYPE_COLOR[e.type] || '#fff';
        if (shapes) {
          if (e.type === 'group') drawShape(ctx, e.type, x, y, r, 'rgba(7,17,27,0.85)', col, isSel ? 2.8 : 1.8);else drawShape(ctx, e.type, x, y, r, col, 'rgba(7,17,27,0.9)', 1);
        } else {
          ctx.fillStyle = col;
          ctx.beginPath();
          ctx.arc(x, y, r * 0.82, 0, Math.PI * 2);
          ctx.fill();
        }
        if (isSel) {
          ctx.globalAlpha = 1;
          ctx.strokeStyle = '#f6d68c';
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.arc(x, y, r + 6, 0, Math.PI * 2);
          ctx.stroke();
        }
        if (isNb) {
          ctx.globalAlpha = 0.95;
          ctx.strokeStyle = 'rgba(244,236,220,0.75)';
          ctx.lineWidth = 1.1;
          ctx.beginPath();
          ctx.arc(x, y, r + 3.6, 0, Math.PI * 2);
          ctx.stroke();
        }
        if (isHov) {
          ctx.globalAlpha = 1;
          ctx.strokeStyle = '#f4ecdc';
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.arc(x, y, r + 4.8, 0, Math.PI * 2);
          ctx.stroke();
        }
        var isMust = isSel || isHov || sel && isNb && nbs.size <= 30;
        // nodes behind the fixed rail or top strip cannot show a label
        if (x >= AX.RAIL + 6 && y >= 44) visList.push({
          e: e,
          x: x,
          y: y,
          r: r,
          isMust: isMust,
          isSel: isSel,
          isNb: isNb,
          isHov: isHov,
          rank: e.rank || 9999,
          local: AX_LOCAL.get(e.key) || 9999
        });
      }
    } catch (err) {
      _iterator6.e(err);
    } finally {
      _iterator6.f();
    }
    ctx.globalAlpha = 1;
    // Candidate selection: selected, hovered and neighbour names first, then by importance rank.
    // At whole-axis zoom no minor name can enter: only the top names and the top name of each type.
    var candSet = new Set(),
      typeBest = {};
    for (var _i2 = 0, _visList = visList; _i2 < _visList.length; _i2++) {
      var q = _visList[_i2];
      if (!typeBest[q.e.type] || q.rank < typeBest[q.e.type].rank) typeBest[q.e.type] = q;
      if (q.isMust || q.rank <= budget.global || budget.local > 0 && q.local <= budget.local) candSet.add(q);
    }
    if (budget.typeTop > 0) {
      var _iterator7 = _createForOfIteratorHelper(TYPE_ORDER),
        _step7;
      try {
        for (_iterator7.s(); !(_step7 = _iterator7.n()).done;) {
          var t = _step7.value;
          if (typeBest[t]) candSet.add(typeBest[t]);
        }
      } catch (err) {
        _iterator7.e(err);
      } finally {
        _iterator7.f();
      }
    }
    if (budget.visTop > 0) visList.slice().sort(function (a, b) {
      return a.rank - b.rank;
    }).slice(0, budget.visTop).forEach(function (q) {
      return candSet.add(q);
    });
    var cand = _toConsumableArray(candSet);
    var pri = function pri(q) {
      return q.isSel ? 0 : q.isHov ? 1 : q.isNb ? 2 : 3;
    };
    cand.sort(function (a, b) {
      return pri(a) - pri(b) || a.rank - b.rank;
    });
    var maxL = Math.min(90, 16 + budget.local * 2 + budget.visTop * 2 + (budget.typeTop ? 6 : 0)) + (sel ? nbs.size : 0);
    var _iterator8 = _createForOfIteratorHelper(cand),
      _step8;
    try {
      for (_iterator8.s(); !(_step8 = _iterator8.n()).done;) {
        var _q = _step8.value;
        if (labels.length >= maxL && !_q.isMust) continue;
        var _col = _q.isSel || _q.isHov ? '#f6d68c' : _q.isNb ? '#f4ecdc' : 'rgba(244,236,220,0.93)';
        var _alpha = _q.isSel || _q.isHov || _q.isMust ? 1 : 0.93;
        if (aTryLabel(ctx, _q.e, _q.x, _q.y, _q.r, (_q.e.rank || 9999) <= 24 || _q.isSel, _col, _alpha, placed, W, H, _q.isSel)) labels.push(_q.e.key);
      }
    } catch (err) {
      _iterator8.e(err);
    } finally {
      _iterator8.f();
    }
    axis.labels = labels;
    axis.labelRects = placed;
    aHeaders(ctx, sx, W, H);
  }
  function aHeaders(ctx, sx, W, H) {
    ctx.save();
    ctx.textBaseline = 'top';
    ctx.textAlign = 'left';
    // fixed top strip with phase names for visible bands
    ctx.fillStyle = 'rgba(7,17,27,0.78)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(228,182,91,0.25)';
    ctx.beginPath();
    ctx.moveTo(0, 46.5);
    ctx.lineTo(W, 46.5);
    ctx.stroke();
    PHASES.forEach(function (ph, i) {
      var x0 = sx(i * AX.PW),
        x1 = sx((i + 1) * AX.PW);
      var vx0 = Math.max(x0, AX.RAIL),
        vx1 = Math.min(x1, W),
        vw = vx1 - vx0;
      if (vw < 80) return;
      var narrow = vw < 200,
        pad = narrow ? 6 : 12;
      ctx.save();
      ctx.beginPath();
      ctx.rect(vx0, 0, vw, 46);
      ctx.clip();
      ctx.font = (narrow ? '600 12px ' : '600 14px ') + 'Baskerville, Georgia, serif';
      ctx.fillStyle = 'rgba(246,214,140,0.96)';
      ctx.fillText(ph.name, vx0 + pad, narrow ? 9 : 8);
      if (!narrow) {
        ctx.font = '11px Candara, "Segoe UI", sans-serif';
        ctx.fillStyle = 'rgba(163,184,201,0.9)';
        ctx.fillText('Phase ' + (i + 1) + ' of 6 · ' + ph.era, vx0 + 12, 27);
      }
      ctx.restore();
    });
    // fixed left lane rail
    var railW = AX.RAIL;
    ctx.fillStyle = 'rgba(7,17,27,0.92)';
    ctx.fillRect(0, 46, railW, H - 46);
    ctx.strokeStyle = 'rgba(126,168,200,0.22)';
    ctx.beginPath();
    ctx.moveTo(railW + 0.5, 46);
    ctx.lineTo(railW + 0.5, H);
    ctx.stroke();
    TYPE_ORDER.forEach(function (t, i) {
      var y0 = Math.max(46, (AX.TOP + i * AX.LH - axis.cam.y) * axis.cam.k);
      var y1 = Math.min(H, (AX.TOP + (i + 1) * AX.LH - axis.cam.y) * axis.cam.k);
      var bandH = y1 - y0;
      if (bandH < 8) return;
      var ty = y0 + bandH / 2;
      ctx.fillStyle = TYPE_COLOR[t];
      ctx.beginPath();
      if (bandH < 22) {
        // compact rows (whole-axis fit, small screens): a small dot and a smaller label on one line
        ctx.arc(9, ty, 3.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.font = '600 ' + Math.max(8.5, Math.min(10.5, bandH - 2.5)).toFixed(1) + 'px Candara, "Segoe UI", sans-serif';
        ctx.fillStyle = 'rgba(226,222,208,0.95)';
        ctx.textBaseline = 'middle';
        ctx.fillText(LANE_LABEL[t] || t.toUpperCase(), 16, ty + 0.5);
      } else {
        ctx.arc(14, ty, 4.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.font = '600 11px Candara, "Segoe UI", sans-serif';
        ctx.fillStyle = 'rgba(226,222,208,0.95)';
        ctx.textBaseline = 'top';
        ctx.fillText(LANE_LABEL[t] || t.toUpperCase(), 24, ty - 6);
      }
    });
    ctx.restore();
  }
  function aLocal(ev) {
    var r = aCanvas.getBoundingClientRect();
    return {
      x: ev.clientX - r.left,
      y: ev.clientY - r.top
    };
  }
  function aHit(x, y) {
    if (x < AX.RAIL && y > 46) return null;
    var c = axis.cam,
      rS = clamp(0.72 + c.k * 0.34, 0.72, 1.42);
    var best = null,
      bs = Infinity;
    var _iterator9 = _createForOfIteratorHelper(aVis),
      _step9;
    try {
      for (_iterator9.s(); !(_step9 = _iterator9.n()).done;) {
        var key = _step9.value;
        var p = AX_POS.get(key);
        var px = (p.x - c.x) * c.k,
          py = (p.y - c.y) * c.k;
        if (px < AX.RAIL && py > 46) continue;
        var dx = px - x,
          dy = py - y,
          d = dx * dx + dy * dy;
        var reach = Math.max(13, (AX_RAD.get(key) || 3) * rS + 5),
          score = d / (reach * reach);
        if (score <= 1 && score < bs) {
          bs = score;
          best = key;
        }
      }
    } catch (err) {
      _iterator9.e(err);
    } finally {
      _iterator9.f();
    }
    return best;
  }
  var aTip = $('tlTip');
  function aShowTip(key, cx, cy) {
    if (!key) {
      aTip.hidden = true;
      return;
    }
    var e = BYKEY.get(key);
    if (!e) {
      aTip.hidden = true;
      return;
    }
    aTip.innerHTML = '<b>' + esc(M.dispName(e)) + '</b><span>' + esc(M.typeName(e.type)) + ' &middot; ' + esc(M.phaseName(e.phase)) + (e.tag ? '<br>' + esc(e.tag) : '') + '</span>';
    aTip.hidden = false;
    var tw = aTip.offsetWidth,
      th = aTip.offsetHeight;
    var tx = cx + 16,
      ty = cy + 16;
    if (tx + tw > window.innerWidth - 8) tx = cx - tw - 12;
    if (ty + th > window.innerHeight - 8) ty = cy - th - 12;
    aTip.style.left = Math.max(8, tx) + 'px';
    aTip.style.top = Math.max(8, ty) + 'px';
  }
  RENDER.axis = function () {
    aCanvas = $('axis');
    aCtx = aCanvas.getContext('2d');
    var rail = $('axisRail');
    rail.innerHTML = PHASES.map(function (p, i) {
      return '<button type="button" data-phase="' + i + '">' + (i + 1) + '. ' + esc(p.name) + '</button>';
    }).join('');
    rail.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-phase]');
      if (b) aJump(+b.getAttribute('data-phase'));
    });
    var chips = $('axisTypes');
    chips.innerHTML = TYPE_ORDER.map(function (t) {
      return '<button type="button" class="chip" data-type="' + t + '" aria-pressed="true"><span class="swatch t-' + t + '" style="background:' + TYPE_COLOR[t] + (t === 'group' ? ';background:transparent;border:2.5px solid ' + TYPE_COLOR[t] + ';border-radius:50%' : '') + '"></span>' + esc(M.typeName(t)) + ' <span class="count">' + ENTRIES.filter(function (e) {
        return e.type === t;
      }).length + '</span></button>';
    }).join('');
    chips.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-type]');
      if (!b) return;
      var t = b.getAttribute('data-type');
      if (axis.types.has(t)) axis.types.delete(t);else axis.types.add(t);
      b.setAttribute('aria-pressed', axis.types.has(t));
      aRefreshVis();
    });
    $('axisZoomIn').addEventListener('click', function () {
      return aZoom(1.3);
    });
    $('axisZoomOut').addEventListener('click', function () {
      return aZoom(0.77);
    });
    $('axisZoom').addEventListener('input', function () {
      var fit = aBaseK();
      var target = fit * (+$('axisZoom').value / 100);
      aZoom(target / axis.cam.k);
    });
    $('axisFitPhase').addEventListener('click', function () {
      return aJump(axis.phase);
    });
    $('axisFitAll').addEventListener('click', aFitAll);
    var drag = null;
    aCanvas.addEventListener('pointerdown', function (ev) {
      aCanvas.setPointerCapture(ev.pointerId);
      drag = {
        x: ev.clientX,
        y: ev.clientY,
        cx: axis.cam.x,
        cy: axis.cam.y,
        moved: false
      };
      aCanvas.classList.add('dragging');
      aTip.hidden = true;
    });
    aCanvas.addEventListener('pointermove', function (ev) {
      if (drag) {
        var dx = ev.clientX - drag.x,
          dy = ev.clientY - drag.y;
        if (Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true;
        axis.cam.x = drag.cx - dx / axis.cam.k;
        axis.cam.y = drag.cy - dy / axis.cam.k;
        requestAxisDraw();
        return;
      }
      var p = aLocal(ev);
      var k = aHit(p.x, p.y);
      if (k !== axis.hover) {
        axis.hover = k;
        aCanvas.style.cursor = k ? 'pointer' : 'grab';
        requestAxisDraw();
      }
      aShowTip(k, ev.clientX, ev.clientY);
    });
    function end(ev, cancelled) {
      if (!drag) return;
      var d = drag;
      drag = null;
      aCanvas.classList.remove('dragging');
      if (!d.moved && !cancelled) {
        var p = aLocal(ev);
        var k = aHit(p.x, p.y);
        if (k) openEntry(k);
      }
    }
    aCanvas.addEventListener('pointerup', function (ev) {
      return end(ev, false);
    });
    aCanvas.addEventListener('pointercancel', function (ev) {
      return end(ev, true);
    });
    aCanvas.addEventListener('pointerleave', function () {
      if (!drag) {
        axis.hover = null;
        aTip.hidden = true;
        requestAxisDraw();
      }
    });
    aCanvas.addEventListener('wheel', function (ev) {
      ev.preventDefault();
      var p = aLocal(ev);
      var c = axis.cam;
      var k2 = clamp(c.k * Math.exp(-ev.deltaY * 0.0014), aFitAllK(), 6);
      var wx = c.x + p.x / c.k,
        wy = c.y + p.y / c.k;
      c.k = k2;
      c.x = wx - p.x / k2;
      c.y = wy - p.y / k2;
      var pct = Math.round(k2 / aBaseK() * 100);
      $('axisZoom').value = clamp(pct, 10, 480);
      $('axisZoomLabel').textContent = pct + '%';
      requestAxisDraw();
    }, {
      passive: false
    });
    aCanvas.addEventListener('keydown', function (ev) {
      var c = axis.cam,
        step = 120;
      var used = true;
      if (ev.key === 'ArrowLeft') c.x -= step / c.k;else if (ev.key === 'ArrowRight') c.x += step / c.k;else if (ev.key === 'ArrowUp') c.y -= step / c.k;else if (ev.key === 'ArrowDown') c.y += step / c.k;else if (ev.key === ']') {
        aJump(Math.min(5, axis.phase + 1));
      } else if (ev.key === '[') {
        aJump(Math.max(0, axis.phase - 1));
      } else if (ev.key === '+' || ev.key === '=') aZoom(1.25);else if (ev.key === '-' || ev.key === '_') aZoom(0.8);else if (ev.key === 'Enter') {
        var k = axis.hover;
        if (!k) {
          var cx = c.x + axis.W / (2 * c.k),
            cy = c.y + axis.H / (2 * c.k);
          var bd = Math.pow(170 / c.k, 2);
          var _iterator0 = _createForOfIteratorHelper(aVis),
            _step0;
          try {
            for (_iterator0.s(); !(_step0 = _iterator0.n()).done;) {
              var key = _step0.value;
              var p = AX_POS.get(key);
              var dx = p.x - cx,
                dy = p.y - cy,
                d = dx * dx + dy * dy;
              if (d < bd) {
                bd = d;
                k = key;
              }
            }
          } catch (err) {
            _iterator0.e(err);
          } finally {
            _iterator0.f();
          }
        }
        if (k) {
          ev.preventDefault();
          openEntry(k);
          return;
        }
        used = false;
      } else used = false;
      if (used) {
        ev.preventDefault();
        requestAxisDraw();
      }
    });
    aResize();
    var start = pendingJump != null ? pendingJump : 0;
    pendingJump = null;
    aJump(start);
    aRefreshVis();
  };
  window.addEventListener('resize', M.debounce(function () {
    if (state.view === 'axis' && aCanvas && !document.getElementById('viewTimeline').hidden) aResize();
  }, 120));
  var pendingJump = null;
  function jumpToPhase(i) {
    if (state.view !== 'axis') {
      pendingJump = i;
      var target = tabHash('axis');
      if (location.hash !== target) location.hash = target;else activate('axis');
    } else {
      aJump(i);
    }
    window.scrollTo({
      top: 0,
      behavior: 'auto'
    });
  }

  /* ============ VIEW 2: LIST ============ */
  var listState = {
    q: '',
    phase: 'all',
    type: 'all',
    limit: 60,
    sort: 'mythic'
  };
  function listFiltered() {
    var nq = norm(listState.q).trim();
    return SORTED.filter(function (e) {
      if (listState.phase !== 'all' && e.phase !== listState.phase) return false;
      if (listState.type !== 'all' && e.type !== listState.type) return false;
      if (!nq) return true;
      return norm(e.title).includes(nq) || norm(e.romanName || '').includes(nq) || norm(e.key.replace(/-/g, ' ')).includes(nq) || (e.aka || []).some(function (a) {
        return norm(a).includes(nq);
      }) || norm(e.tag).includes(nq) || norm(e.desc).includes(nq);
    });
  }
  function listSorted() {
    var list = listFiltered();
    if (listState.sort === 'importance') list.sort(function (a, b) {
      return (a.rank || 9999) - (b.rank || 9999) || M.globalOrder(a) - M.globalOrder(b);
    });
    return list;
  }
  function renderListCards() {
    var list = listSorted();
    var shown = list.slice(0, listState.limit);
    var html = shown.map(function (e) {
      return '<button type="button" class="entry-card" data-entry="' + esc(e.key) + '">' + shape(e.type) + '<span><b>' + esc(M.dispName(e)) + '</b><span class="ec-tag">' + esc(e.tag || e.desc) + '</span>' + '<span class="ec-note study-note">' + esc(e.desc) + '</span>' + '<span class="ec-meta" style="display:block">' + esc(M.typeName(e.type)) + ' &middot; ' + esc(M.phaseName(e.phase)) + (e.group ? ' &middot; ' + esc(e.group) : '') + ' &middot; ' + (NB.get(e.key) || []).length + ' links &middot; importance #' + (e.rank || '?') + '</span></span></button>';
    }).join('');
    var more = $('listMore');
    if (list.length > shown.length) {
      more.hidden = false;
      more.textContent = 'Show ' + Math.min(60, list.length - shown.length) + ' more of ' + (list.length - shown.length) + ' remaining';
    } else more.hidden = true;
    $('listStat').innerHTML = '<b>' + list.length + '</b> of ' + ENTRIES.length + ' entries' + (list.length ? ' &middot; showing ' + shown.length : '');
    $('entryList').innerHTML = shown.length ? html : '<p class="muted">No entries match these words. Try another spelling or clear the filters.</p>';
    refreshPrint();
  }
  RENDER.list = function () {
    $('listPhase').innerHTML = '<option value="all">All phases</option>' + PHASES.map(function (p) {
      return '<option value="' + p.key + '">' + esc(p.name) + '</option>';
    }).join('');
    $('listType').innerHTML = '<option value="all">All types</option>' + TYPE_ORDER.map(function (t) {
      return '<option value="' + t + '">' + esc(M.typeName(t)) + '</option>';
    }).join('');
    var qEl = $('listQ');
    qEl.addEventListener('input', M.debounce(function () {
      listState.q = qEl.value;
      listState.limit = 60;
      renderListCards();
    }, 140));
    $('listQClear').addEventListener('click', function () {
      qEl.value = '';
      listState.q = '';
      listState.limit = 60;
      renderListCards();
      qEl.focus();
    });
    $('listPhase').addEventListener('change', function (ev) {
      listState.phase = ev.target.value;
      listState.limit = 60;
      renderListCards();
    });
    $('listType').addEventListener('change', function (ev) {
      listState.type = ev.target.value;
      listState.limit = 60;
      renderListCards();
    });
    $('listSort').addEventListener('change', function (ev) {
      listState.sort = ev.target.value;
      listState.limit = 60;
      renderListCards();
    });
    $('listMore').addEventListener('click', function () {
      listState.limit += 60;
      renderListCards();
    });
    renderListCards();
  };

  /* ============ VIEW 3: PHASES ============ */
  var PHASE_TEXT = {
    creation: 'Begins with Chaos and the first powers, then the Titans, the Titanomachy, and the making of the world and of humankind.',
    olympians: 'Zeus and his brothers and sisters hold Olympus. Here are their domains, their loves and quarrels, and the myths told about them.',
    heroes: 'The age of heroes before Troy: Perseus, Heracles, Theseus, Jason, the house of Thebes, Crete, and the heroes of Attica.',
    trojan: 'The judgement of Paris, the Iliad, the Wooden Horse, and the sack of Troy.',
    returns: 'The Greeks sail home from Troy. Odysseus wanders for ten years. Aeneas leaves Troy and travels to Italy.',
    legacy: 'Roman legend: the kings, the early Republic, and the later fame of Greek heroes in the Roman world.'
  };
  RENDER.phases = function () {
    var grid = $('phaseGrid');
    grid.innerHTML = PHASES.map(function (ph, i) {
      var list = SORTED.filter(function (e) {
        return e.phase === ph.key;
      });
      var counts = TYPE_ORDER.map(function (t) {
        return [t, list.filter(function (e) {
          return e.type === t;
        }).length];
      }).filter(function (x) {
        return x[1];
      });
      var top = list.slice().sort(function (a, b) {
        return (a.rank || 9999) - (b.rank || 9999);
      }).slice(0, 6).map(function (e) {
        return e.key;
      });
      return '<article class="panel phase-card" style="cursor:default"><span class="pc-num" aria-hidden="true">' + (i + 1) + '</span>' + '<span class="pc-era">' + esc(ph.era) + '</span><h3>' + esc(ph.name) + '</h3>' + '<p>' + esc(ph.blurb) + '. ' + esc(PHASE_TEXT[ph.key] || '') + '</p>' + '<div class="pc-counts"><span class="badge phase">' + list.length + ' entries</span>' + counts.map(function (_ref) {
        var _ref2 = _slicedToArray(_ref, 2),
          t = _ref2[0],
          n = _ref2[1];
        return '<span class="badge ' + t + '">' + shape(t) + esc(M.typeName(t)) + ' ' + n + '</span>';
      }).join('') + '</div>' + '<div class="pc-sample"><span class="tag-label">Major names by importance</span><div class="member-chips" style="margin-top:6px">' + top.map(function (k) {
        return entryBtn(k);
      }).join('') + '</div></div>' + '<div style="margin-top:8px"><button type="button" class="btn small" data-goto-phase="' + i + '">Open ' + esc(ph.name) + ' on the axis &rarr;</button></div></article>';
    }).join('');
    grid.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-goto-phase]');
      if (!b) return;
      jumpToPhase(+b.getAttribute('data-goto-phase'));
    });
    refreshPrint();
  };

  /* ============ VIEW 4: GENEALOGY ============ */
  var childrenOf = new Map(),
    parentsOf = new Map();
  EDGES.forEach(function (_ref3) {
    var _ref4 = _slicedToArray(_ref3, 3),
      a = _ref4[0],
      b = _ref4[1],
      rel = _ref4[2];
    if (rel !== 'parent' || !BYKEY.has(a) || !BYKEY.has(b)) return;
    if (BYKEY.get(a).type === 'group' || BYKEY.get(b).type === 'group') return;
    if (!childrenOf.has(a)) childrenOf.set(a, []);
    childrenOf.get(a).push(b);
    if (!parentsOf.has(b)) parentsOf.set(b, []);
    parentsOf.get(b).push(a);
  });
  function descendantCount(root) {
    var seen = new Set([root]);
    var stack = [root];
    while (stack.length) {
      var x = stack.pop();
      var _iterator1 = _createForOfIteratorHelper(childrenOf.get(x) || []),
        _step1;
      try {
        for (_iterator1.s(); !(_step1 = _iterator1.n()).done;) {
          var c = _step1.value;
          if (!seen.has(c)) {
            seen.add(c);
            stack.push(c);
          }
        }
      } catch (err) {
        _iterator1.e(err);
      } finally {
        _iterator1.f();
      }
    }
    return seen.size;
  }
  var HOUSES = function () {
    var roots = [];
    var _iterator10 = _createForOfIteratorHelper(childrenOf),
      _step10;
    try {
      for (_iterator10.s(); !(_step10 = _iterator10.n()).done;) {
        var _step10$value = _slicedToArray(_step10.value, 2),
          k = _step10$value[0],
          kids = _step10$value[1];
        var e = BYKEY.get(k);
        if (!e || !kids.length) continue;
        if (parentsOf.has(k)) continue;
        if (!['god', 'hero', 'monster'].includes(e.type)) continue;
        var n = descendantCount(k);
        if (n >= 4) roots.push({
          key: k,
          n: n
        });
      }
    } catch (err) {
      _iterator10.e(err);
    } finally {
      _iterator10.f();
    }
    roots.sort(function (a, b) {
      return b.n - a.n || BYKEY.get(a.key).title.localeCompare(BYKEY.get(b.key).title);
    });
    return roots.slice(0, 30);
  }();
  var genState = {
    house: 0,
    q: ''
  };
  function genTree(key, depth, budget, shown) {
    var kids = (childrenOf.get(key) || []).filter(function (k) {
      return !shown.has(k);
    }).sort(function (a, b) {
      return M.globalOrder(BYKEY.get(a)) - M.globalOrder(BYKEY.get(b));
    });
    if (!kids.length || depth > 20) return '';
    var items = [];
    var _iterator11 = _createForOfIteratorHelper(kids),
      _step11;
    try {
      for (_iterator11.s(); !(_step11 = _iterator11.n()).done;) {
        var k = _step11.value;
        if (shown.has(k)) continue;
        if (budget.n <= 0) {
          items.push('<li><span class="small muted">More names are cut off here. Pick a smaller house to see every branch.</span></li>');
          budget.cut = true;
          break;
        }
        shown.add(k);
        budget.n--;
        var e = BYKEY.get(k);
        var sub = genTree(k, depth + 1, budget, shown);
        var btn = '<button type="button" class="tnode" data-entry="' + esc(k) + '">' + shape(e.type) + '<span>' + esc(M.dispName(e)) + '</span></button>';
        if (sub) items.push('<li><details' + (depth < 1 ? ' open' : '') + '><summary><span class="tw" aria-hidden="true">&#9656;</span>' + btn + '</summary><ul>' + sub + '</ul></details></li>');else items.push('<li>' + btn + '</li>');
      }
    } catch (err) {
      _iterator11.e(err);
    } finally {
      _iterator11.f();
    }
    return items.join('');
  }
  function renderHouseList() {
    var nq = norm(genState.q).trim();
    var el = $('houseList');
    el.innerHTML = HOUSES.map(function (h, i) {
      var e = BYKEY.get(h.key);
      if (nq && !norm(M.dispName(e)).includes(nq)) return '';
      return '<button type="button" class="house-btn" data-house="' + i + '" aria-current="' + (i === genState.house) + '"><span>' + esc(M.dispName(e)) + '</span><span class="n">' + h.n + '</span></button>';
    }).join('') || '<p class="small muted" style="padding:6px 10px">No house matches that name.</p>';
  }
  function renderTree() {
    var h = HOUSES[genState.house];
    if (!h) return;
    var root = BYKEY.get(h.key);
    var budget = {
      n: 700,
      cut: false
    };
    var sub = genTree(h.key, 0, budget, new Set([h.key]));
    $('treeWrap').innerHTML = '<h3>Descendants of ' + esc(M.dispName(root)) + '</h3>' + '<p class="tree-note">' + h.n + ' names in the notes trace their parent links back to ' + esc(M.dispName(root)) + '. ' + 'Lines run from parent to child, and each name is drawn once under the first parent reached. ' + 'A name with a triangle opens to show its children; click any name to read it, including its spouse, consorts, and other links.</p>' + '<div class="tree"><ul><li><button type="button" class="tnode" data-entry="' + esc(h.key) + '">' + shape(root.type) + '<span>' + esc(M.dispName(root)) + '</span><span class="role">root</span></button>' + (sub ? '<ul>' + sub + '</ul>' : '<p class="small muted">No children are recorded in the notes for this figure.</p>') + '</li></ul></div>' + (budget.cut ? '<p class="small muted" style="margin-top:10px">This tree is large, so it stops at ' + (700 - budget.n) + ' names. Pick a smaller house on the left to see every branch.</p>' : '');
    refreshPrint();
  }
  function printTree(key, depth, budget, shown) {
    var kids = (childrenOf.get(key) || []).filter(function (k) {
      return !shown.has(k);
    }).sort(function (a, b) {
      return M.globalOrder(BYKEY.get(a)) - M.globalOrder(BYKEY.get(b));
    });
    if (!kids.length || depth > 20) return '';
    var out = '<ul>';
    var _iterator12 = _createForOfIteratorHelper(kids),
      _step12;
    try {
      for (_iterator12.s(); !(_step12 = _iterator12.n()).done;) {
        var k = _step12.value;
        if (shown.has(k)) continue;
        if (budget.n <= 0) {
          budget.cut = true;
          break;
        }
        shown.add(k);
        budget.n--;
        var e = BYKEY.get(k);
        out += '<li>' + esc(M.dispName(e)) + ' <span class="small">(' + esc(M.typeName(e.type)) + ')</span>' + printTree(k, depth + 1, budget, shown) + '</li>';
      }
    } catch (err) {
      _iterator12.e(err);
    } finally {
      _iterator12.f();
    }
    return out + '</ul>';
  }
  RENDER.genealogy = function () {
    var list = $('houseList');
    list.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-house]');
      if (!b) return;
      genState.house = +b.getAttribute('data-house');
      renderHouseList();
      renderTree();
      $('treeWrap').scrollIntoView({
        block: 'nearest',
        behavior: 'auto'
      });
    });
    $('houseQ').addEventListener('input', M.debounce(function () {
      genState.q = $('houseQ').value;
      renderHouseList();
    }, 120));
    $('treeWrap').addEventListener('click', function (ev) {
      if (ev.target.closest('.tnode')) ev.preventDefault();
    });
    renderHouseList();
    renderTree();
  };

  /* ============ VIEW 5: GROUPS ============ */
  function membersOfGroup(g) {
    var set = new Set();
    var _iterator13 = _createForOfIteratorHelper(NB.get(g.key) || []),
      _step13;
    try {
      for (_iterator13.s(); !(_step13 = _iterator13.n()).done;) {
        var n = _step13.value;
        if (n.rel !== 'member') continue;
        var e = BYKEY.get(n.key);
        if (e && e.type !== 'group') set.add(e.key);
      }
    } catch (err) {
      _iterator13.e(err);
    } finally {
      _iterator13.f();
    }
    var gt = norm(g.title).replace(/^the /, '');
    var gk = norm(g.key.replace(/-/g, ' '));
    var _iterator14 = _createForOfIteratorHelper(ENTRIES),
      _step14;
    try {
      for (_iterator14.s(); !(_step14 = _iterator14.n()).done;) {
        var _e2 = _step14.value;
        if (!_e2.group) continue;
        var eg = norm(_e2.group);
        if (eg === gt || eg === gk || eg + 's' === gt || eg + 's' === gk || eg === gt + 's') set.add(_e2.key);
      }
    } catch (err) {
      _iterator14.e(err);
    } finally {
      _iterator14.f();
    }
    return _toConsumableArray(set).sort(function (a, b) {
      return M.globalOrder(BYKEY.get(a)) - M.globalOrder(BYKEY.get(b));
    });
  }
  var groupsState = {
    expanded: new Set()
  };
  function sortByImp(keys) {
    return keys.slice().sort(function (a, b) {
      return (BYKEY.get(a).rank || 9999) - (BYKEY.get(b).rank || 9999) || M.globalOrder(BYKEY.get(a)) - M.globalOrder(BYKEY.get(b));
    });
  }
  function groupData() {
    return ENTRIES.filter(function (e) {
      return e.type === 'group';
    }).map(function (g) {
      return {
        g: g,
        members: membersOfGroup(g)
      };
    }).sort(function (a, b) {
      return b.members.length - a.members.length || a.g.title.localeCompare(b.g.title);
    });
  }
  RENDER.groups = function () {
    var groups = groupData();
    function drawGroups() {
      $('groupEntries').innerHTML = groups.map(function (x) {
        var open = groupsState.expanded.has(x.g.key),
          keys = sortByImp(x.members),
          lim = open ? keys.length : 24;
        var more = x.members.length > 24 ? '<button type="button" class="mchip" data-expand="' + esc(x.g.key) + '" aria-expanded="' + (open ? 'true' : 'false') + '">' + (open ? 'Show fewer' : '+' + (x.members.length - 24) + ' more') + '</button>' : '';
        return '<article class="panel gcard" style="cursor:default"><button type="button" class="g-open" data-entry="' + esc(x.g.key) + '"><h3>' + esc(M.dispName(x.g)) + '</h3></button>' + '<div class="g-tag">' + esc(x.g.tag || '') + '</div>' + '<div class="small muted">' + x.members.length + ' member' + (x.members.length === 1 ? '' : 's') + ' in the notes' + (x.g.group ? ' &middot; ' + esc(x.g.group) : '') + ' &middot; members in importance order</div>' + '<div class="member-chips">' + (x.members.length ? keys.slice(0, lim).map(function (k) {
          return entryBtn(k);
        }).join('') + more : '<span class="small muted">No member links are recorded yet.</span>') + '</div></article>';
      }).join('');
      var tagMap = new Map();
      var _iterator15 = _createForOfIteratorHelper(ENTRIES),
        _step15;
      try {
        for (_iterator15.s(); !(_step15 = _iterator15.n()).done;) {
          var e = _step15.value;
          if (!e.group) continue;
          if (!tagMap.has(e.group)) tagMap.set(e.group, []);
          tagMap.get(e.group).push(e.key);
        }
      } catch (err) {
        _iterator15.e(err);
      } finally {
        _iterator15.f();
      }
      var tags = _toConsumableArray(tagMap.entries()).filter(function (x) {
        return x[1].length >= 3;
      }).sort(function (a, b) {
        return b[1].length - a[1].length || a[0].localeCompare(b[0]);
      });
      $('groupTags').innerHTML = tags.map(function (_ref5) {
        var _ref6 = _slicedToArray(_ref5, 2),
          name = _ref6[0],
          keys = _ref6[1];
        var sortedKeys = sortByImp(keys),
          open = groupsState.expanded.has('tag:' + name),
          lim = open ? sortedKeys.length : 30;
        var more = sortedKeys.length > 30 ? '<button type="button" class="mchip" data-expand="tag:' + esc(name) + '" aria-expanded="' + (open ? 'true' : 'false') + '">' + (open ? 'Show fewer' : '+' + (sortedKeys.length - 30) + ' more') + '</button>' : '';
        return '<article class="panel gcard" style="cursor:default"><h3>' + esc(name) + ' <span class="badge soft">' + keys.length + '</span></h3>' + '<div class="member-chips">' + sortedKeys.slice(0, lim).map(function (k) {
          return entryBtn(k);
        }).join('') + more + '</div></article>';
      }).join('');
      refreshPrint();
    }
    drawGroups();
    function onExpand(ev) {
      var b = ev.target.closest('[data-expand]');
      if (!b) return;
      var k = b.getAttribute('data-expand');
      if (groupsState.expanded.has(k)) groupsState.expanded.delete(k);else groupsState.expanded.add(k);
      drawGroups();
    }
    $('groupEntries').addEventListener('click', onExpand);
    $('groupTags').addEventListener('click', onExpand);
  };

  /* ============ VIEW 6: TYPES ============ */
  RENDER.types = function () {
    $('typeGrid').innerHTML = TYPE_ORDER.map(function (t) {
      var list = ENTRIES.filter(function (e) {
        return e.type === t;
      });
      var phaseCounts = PHASES.map(function (p) {
        return [p.name, list.filter(function (e) {
          return e.phase === p.key;
        }).length];
      });
      var max = _callSpread(Math.max, Math, [1].concat(_toConsumableArray(phaseCounts.map(function (x) {
        return x[1];
      }))));
      var bars = phaseCounts.map(function (_ref7) {
        var _ref8 = _slicedToArray(_ref7, 2),
          name = _ref8[0],
          n = _ref8[1];
        return '<span>' + esc(name) + '</span><span class="bar"><i style="width:' + Math.round(n / max * 100) + '%;background:' + TYPE_COLOR[t] + '"></i></span><b>' + n + '</b>';
      }).join('');
      var top = list.slice().sort(function (a, b) {
        return (a.rank || 9999) - (b.rank || 9999);
      }).slice(0, 8).map(function (e) {
        return e.key;
      });
      return '<article class="panel type-card"><h3><span class="shape t-' + t + '" style="width:16px;height:16px"></span>' + esc(M.typeName(t)) + ' <span class="badge soft">' + list.length + '</span></h3>' + '<p class="tc-sub">' + esc(CLAIM[t] || '') + '</p>' + '<div class="bars" aria-label="Entries by phase for ' + esc(M.typeName(t)) + '">' + bars + '</div>' + '<div class="top-list"><span class="tag-label" style="width:100%">Key names by importance</span>' + top.map(function (k) {
        return entryBtn(k);
      }).join('') + '</div></article>';
    }).join('');
    refreshPrint();
  };

  /* ============ VIEW 7: CONNECTIONS ============ */
  var EDGES_BY_REL = {};
  EDGES.forEach(function (_ref9) {
    var _ref0 = _slicedToArray(_ref9, 3),
      a = _ref0[0],
      b = _ref0[1],
      rel = _ref0[2];
    if (!BYKEY.has(a) || !BYKEY.has(b)) return;
    (EDGES_BY_REL[rel] = EDGES_BY_REL[rel] || []).push([a, b]);
  });
  var REL_ORDER = Object.keys(RELS).filter(function (r) {
    return (EDGES_BY_REL[r] || []).length;
  });
  var conn = {
    rel: 'helps',
    q: '',
    limit: 80,
    focus: null
  };
  function connFiltered() {
    if (conn.focus) return EDGES_BY_REL[conn.rel].filter(function (_ref1) {
      var _ref10 = _slicedToArray(_ref1, 2),
        a = _ref10[0],
        b = _ref10[1];
      return a === conn.focus || b === conn.focus;
    });
    var nq = norm(conn.q).trim();
    var list = EDGES_BY_REL[conn.rel];
    if (nq) list = list.filter(function (_ref11) {
      var _ref12 = _slicedToArray(_ref11, 2),
        a = _ref12[0],
        b = _ref12[1];
      return norm(M.dispName(BYKEY.get(a))).includes(nq) || norm(M.dispName(BYKEY.get(b))).includes(nq);
    });
    return list;
  }
  function renderConnRows() {
    var rel = conn.rel;
    var info = RELS[rel];
    document.querySelectorAll('#relPick .rel-btn').forEach(function (b) {
      return b.setAttribute('aria-pressed', b.getAttribute('data-rel') === rel ? 'true' : 'false');
    });
    $('connTitle').textContent = info.out;
    $('connDesc').textContent = 'Every "' + info.out + '" link in the notes' + (info.in !== info.out ? ' (shown in the reverse direction as "' + info.in + '")' : '') + '. Select a name to open it.';
    var list = connFiltered();
    var shown = list.slice(0, conn.limit);
    var html = '';
    if (conn.focus) {
      var fe = BYKEY.get(conn.focus);
      html += '<div class="conn-row" style="border-bottom:1px solid var(--line)"><span>Showing only links of <b>' + esc(M.dispName(fe)) + '</b> in this relation.</span><button type="button" class="btn small" id="connClearFocus">Show all links</button></div>';
    }
    html += shown.map(function (_ref13) {
      var _ref14 = _slicedToArray(_ref13, 2),
        a = _ref14[0],
        b = _ref14[1];
      return '<div class="conn-row">' + entryBtn(a) + '<span class="arr" aria-hidden="true">&rarr;</span><span class="small muted">' + esc(RELS[rel].out) + '</span><span class="arr" aria-hidden="true">&rarr;</span>' + entryBtn(b) + '</div>';
    }).join('') || '<p class="muted">' + (conn.focus ? 'No links of this relation for this entry. Pick another relation on the left.' : 'No links match these words.') + '</p>';
    $('connRows').innerHTML = html;
    var more = $('connMore');
    if (list.length > shown.length) {
      more.hidden = false;
      more.textContent = 'Show ' + Math.min(120, list.length - shown.length) + ' more of ' + (list.length - shown.length) + ' remaining';
    } else more.hidden = true;
    $('connStat').innerHTML = '<b>' + list.length + '</b> links shown' + (list.length > shown.length ? ' (' + shown.length + ' on screen)' : '');
    var cf = $('connClearFocus');
    if (cf) cf.addEventListener('click', function () {
      conn.focus = null;
      conn.limit = 80;
      renderConnRows();
    });
    refreshPrint();
  }
  function highlightConn(key) {
    if (!rendered.connections) return;
    conn.focus = key;
    conn.limit = 80;
    renderConnRows();
  }
  RENDER.connections = function () {
    $('relPick').innerHTML = REL_ORDER.map(function (r) {
      return '<button type="button" class="rel-btn" data-rel="' + r + '" aria-pressed="' + (r === conn.rel) + '"><span>' + esc(RELS[r].out) + '</span><span class="n">' + EDGES_BY_REL[r].length + '</span></button>';
    }).join('');
    $('relPick').addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-rel]');
      if (!b) return;
      conn.rel = b.getAttribute('data-rel');
      conn.focus = null;
      conn.q = '';
      $('connQ').value = '';
      conn.limit = 80;
      renderConnRows();
    });
    var qEl = $('connQ');
    qEl.addEventListener('input', M.debounce(function () {
      conn.q = qEl.value;
      conn.focus = null;
      conn.limit = 80;
      renderConnRows();
    }, 130));
    $('connMore').addEventListener('click', function () {
      conn.limit += 120;
      renderConnRows();
    });
    var hubs = byDeg(ENTRIES.map(function (e) {
      return e.key;
    })).slice(0, 14);
    $('hubList').innerHTML = hubs.map(function (k) {
      return entryBtn(k);
    }).join('');
    renderConnRows();
  };

  /* ---- print block: a readable list of the entries in view, never a picture ---- */
  function printEntryLi(e, withRank) {
    return '<li><b>' + esc(M.dispName(e)) + '</b> <span>' + esc(M.typeName(e.type)) + ' &middot; ' + esc(M.phaseName(e.phase)) + (withRank ? ' &middot; importance #' + (e.rank || '?') : '') + (e.tag ? ' &mdash; ' + esc(e.tag) : '') + '</span><br><em>Sources: ' + esc(Object.keys(e.src).map(function (k) {
      return M.SRC[k] ? M.SRC[k].short + ' p. ' + e.src[k].join(', ') : k;
    }).join('; ')) + '</em></li>';
  }
  function refreshPrint() {
    var el = $('printBlock');
    if (!el) return;
    if (document.body.getAttribute('data-view') !== 'timeline') return;
    var v = state.view;
    if (v === 'axis') {
      var list = SORTED.filter(function (e) {
        return aVis.has(e.key);
      });
      var off = TYPE_ORDER.filter(function (t) {
        return !axis.types.has(t);
      }).map(function (t) {
        return M.typeName(t);
      });
      el.innerHTML = '<h2>Timeline axis &mdash; entries in view</h2><p class="print-meta">' + list.length + ' of ' + ENTRIES.length + ' entries, in mythic order' + (off.length ? ' &middot; types hidden: ' + esc(off.join(', ')) : '') + '. Printed from mythology-web.html.</p>' + '<ol class="print-entries plist">' + list.map(function (e) {
        return printEntryLi(e, false);
      }).join('') + '</ol>';
    } else if (v === 'list') {
      var _list = listSorted();
      el.innerHTML = '<h2>List &mdash; entries in view</h2><p class="print-meta">' + _list.length + ' of ' + ENTRIES.length + ' entries' + (listState.q ? ' &middot; search: ' + esc(listState.q) : '') + (listState.phase !== 'all' ? ' &middot; phase: ' + esc(M.phaseName(listState.phase)) : '') + (listState.type !== 'all' ? ' &middot; type: ' + esc(M.typeName(listState.type)) : '') + ' &middot; sorted by ' + (listState.sort === 'importance' ? 'importance' : 'mythic order') + '.</p>' + '<ol class="print-entries">' + _list.map(function (e) {
        return printEntryLi(e, true);
      }).join('') + '</ol>';
    } else if (v === 'phases') {
      var html = '<h2>Six phases of mythic time &mdash; entries in view</h2><p class="print-meta">' + ENTRIES.length + ' entries grouped by phase, each group in mythic order.</p>';
      var _iterator16 = _createForOfIteratorHelper(PHASES),
        _step16;
      try {
        var _loop = function _loop() {
          var ph = _step16.value;
          var list = SORTED.filter(function (e) {
            return e.phase === ph.key;
          });
          html += '<h3>' + esc(ph.name) + ' (' + esc(ph.era) + ') &middot; ' + list.length + ' entries</h3><ol class="print-entries plist">' + list.map(function (e) {
            return printEntryLi(e, false);
          }).join('') + '</ol>';
        };
        for (_iterator16.s(); !(_step16 = _iterator16.n()).done;) {
          _loop();
        }
      } catch (err) {
        _iterator16.e(err);
      } finally {
        _iterator16.f();
      }
      el.innerHTML = html;
    } else if (v === 'genealogy') {
      var h = HOUSES[genState.house];
      if (!h) {
        el.innerHTML = '';
        return;
      }
      var root = BYKEY.get(h.key),
        budget = {
          n: 700,
          cut: false
        };
      var tree = printTree(h.key, 0, budget, new Set([h.key]));
      el.innerHTML = '<h2>Genealogy &mdash; descendants of ' + esc(M.dispName(root)) + '</h2><p class="print-meta">' + h.n + ' names trace their parent links back to ' + esc(M.dispName(root)) + '. Parent to child, each name once under the first parent reached.' + (budget.cut ? ' Stops at 700 names.' : '') + '</p>' + '<ul class="print-tree"><li><b>' + esc(M.dispName(root)) + '</b> <span class="small">(' + esc(M.typeName(root.type)) + ', root)</span>' + tree + '</li></ul>';
    } else if (v === 'groups') {
      var groups = groupData();
      var tagMap = new Map();
      var _iterator17 = _createForOfIteratorHelper(ENTRIES),
        _step17;
      try {
        for (_iterator17.s(); !(_step17 = _iterator17.n()).done;) {
          var e = _step17.value;
          if (!e.group) continue;
          if (!tagMap.has(e.group)) tagMap.set(e.group, []);
          tagMap.get(e.group).push(e.key);
        }
      } catch (err) {
        _iterator17.e(err);
      } finally {
        _iterator17.f();
      }
      var tags = _toConsumableArray(tagMap.entries()).filter(function (x) {
        return x[1].length >= 3;
      }).sort(function (a, b) {
        return b[1].length - a[1].length || a[0].localeCompare(b[0]);
      });
      var _html = '<h2>Groups and companies &mdash; entries in view</h2><p class="print-meta">' + groups.length + ' named groups and ' + tags.length + ' group tags. Members in importance order.</p><h3>Named groups</h3><ol class="print-groups">';
      _html += groups.map(function (x) {
        return '<li><b>' + esc(M.dispName(x.g)) + '</b> &middot; ' + x.members.length + ' members' + (x.g.tag ? ' &mdash; ' + esc(x.g.tag) : '') + '<br><span>' + esc(sortByImp(x.members).map(function (k) {
          return M.dispName(BYKEY.get(k));
        }).join(', ') || 'none recorded') + '</span></li>';
      }).join('');
      _html += '</ol><h3>Group tags</h3><ol class="print-groups">';
      _html += tags.map(function (_ref15) {
        var _ref16 = _slicedToArray(_ref15, 2),
          name = _ref16[0],
          keys = _ref16[1];
        return '<li><b>' + esc(name) + '</b> &middot; ' + keys.length + ' entries<br><span>' + esc(sortByImp(keys).map(function (k) {
          return M.dispName(BYKEY.get(k));
        }).join(', ')) + '</span></li>';
      }).join('');
      el.innerHTML = _html + '</ol>';
    } else if (v === 'types') {
      var _html2 = '<h2>Entry types &mdash; entries in view</h2><p class="print-meta">' + ENTRIES.length + ' entries in six types, with key names by importance and a phase breakdown.</p>';
      var _iterator18 = _createForOfIteratorHelper(TYPE_ORDER),
        _step18;
      try {
        var _loop2 = function _loop2() {
          var t = _step18.value;
          var list = ENTRIES.filter(function (e) {
            return e.type === t;
          });
          var keys = list.slice().sort(function (a, b) {
            return (a.rank || 9999) - (b.rank || 9999);
          }).slice(0, 10);
          var phases = PHASES.map(function (p) {
            return p.name + ': ' + list.filter(function (e) {
              return e.phase === p.key;
            }).length;
          }).join(' &middot; ');
          _html2 += '<h3>' + esc(M.typeName(t)) + ' &middot; ' + list.length + ' entries</h3><p>' + esc(CLAIM[t] || '') + '</p><p class="print-meta">' + esc(phases) + '</p><p><b>Key names:</b> ' + keys.map(function (e) {
            return esc(M.dispName(e));
          }).join(', ') + '</p>';
        };
        for (_iterator18.s(); !(_step18 = _iterator18.n()).done;) {
          _loop2();
        }
      } catch (err) {
        _iterator18.e(err);
      } finally {
        _iterator18.f();
      }
      el.innerHTML = _html2;
    } else if (v === 'connections') {
      var info = RELS[conn.rel],
        _list2 = connFiltered();
      var _html3 = '<h2>Connections &mdash; ' + esc(info.out) + '</h2><p class="print-meta">' + _list2.length + ' links' + (conn.focus ? ' for ' + esc(M.dispName(BYKEY.get(conn.focus))) : '') + ' &middot; ' + esc('Every "' + info.out + '" link in the notes' + (info.in !== info.out ? ' (reverse direction: "' + info.in + '")' : '') + '.') + '</p><ol class="print-entries plist">';
      _html3 += _list2.map(function (_ref17) {
        var _ref18 = _slicedToArray(_ref17, 2),
          a = _ref18[0],
          b = _ref18[1];
        return '<li><b>' + esc(M.dispName(BYKEY.get(a))) + '</b> &rarr; ' + esc(info.out) + ' &rarr; <b>' + esc(M.dispName(BYKEY.get(b))) + '</b></li>';
      }).join('');
      el.innerHTML = _html3 + '</ol>';
    }
  }
  window.__mythTl = {
    open: activate,
    refreshPrint: refreshPrint,
    last: function last() {
      return state.view;
    },
    view: function view() {
      return state.view;
    },
    labels: function labels() {
      return axis.labels.slice();
    },
    rects: function rects() {
      return axis.labelRects.slice();
    },
    allowed: function allowed() {
      return _toConsumableArray(aWholeAxisAllowed());
    },
    zoom: function zoom() {
      return axis.cam.k;
    },
    rel: function rel() {
      return axis.cam.k / aBaseK();
    }
  };

  /* ---- start: the timeline view is opened by the page router (#timeline or #timeline=<tab>) ---- */
})();