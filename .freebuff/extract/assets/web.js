function _toConsumableArray(r) { var a = _iterableToArray(r); return a === r ? _arrayLikeToArray(r) : a || _unsupportedIterableToArray(r) || _nonIterableSpread(); }
function _nonIterableSpread() { throw new TypeError("Invalid attempt to spread non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); }
function _iterableToArray(r) { var e = "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (Array.isArray(r) && (null == e || e === ("undefined" != typeof Symbol && [][Symbol.iterator]) || e === []["@@iterator"])) return r; if (null != e) { for (var t, o = [], a = e.call(r); !(t = a.next()).done;) o.push(t.value); return o; } }
function _createForOfIteratorHelper(r, t) { var e = "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (!e) { if (Array.isArray(r) || (e = _unsupportedIterableToArray(r)) || t && r && "number" == typeof r.length) { e && (r = e); var _n = 0, F = function F() {}; return { s: F, n: function n() { return _n >= r.length ? { done: !0 } : { done: !1, value: r[_n++] }; }, e: function e(r) { throw r; }, f: F }; } throw new TypeError("Invalid attempt to iterate non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); } var o, a = !0, i = !1; return { s: function s() { e = e.call(r); }, n: function n() { var r = e.next(); return a = r.done, r; }, e: function e(r) { i = !0, o = r; }, f: function f() { try { if (!a) { var r = e.return; if (null != r && (r = r.call(e), Object(r) !== r)) throw TypeError("iterator result is not an object"); } } finally { if (i) throw o; } } }; }
function _slicedToArray(r, e) { return _iterableToArrayLimit(r, e) || _unsupportedIterableToArray(r, e) || _nonIterableRest(); }
function _nonIterableRest() { throw new TypeError("Invalid attempt to destructure non-iterable instance.\nIn order to be iterable, non-array objects must have a [Symbol.iterator]() method."); }
function _unsupportedIterableToArray(r, a) { if (r) { if ("string" == typeof r) return _arrayLikeToArray(r, a); var t = {}.toString.call(r).slice(8, -1); return "Object" === t && r.constructor && (t = r.constructor.name), "Map" === t || "Set" === t ? Array.from(r) : "Arguments" === t || /^(?:Ui|I)nt(?:8|16|32)(?:Clamped)?Array$/.test(t) ? _arrayLikeToArray(r, a) : void 0; } }
function _arrayLikeToArray(r, a) { (null == a || a > r.length) && (a = r.length); for (var e = 0, n = Array(a); e < a; e++) n[e] = r[e]; return n; }
function _iterableToArrayLimit(r, l) { var t = null == r ? null : "undefined" != typeof Symbol && r[Symbol.iterator] || r["@@iterator"]; if (Array.isArray(r) && (null == t || t === ("undefined" != typeof Symbol && [][Symbol.iterator]) || t === []["@@iterator"])) return r; if (null != t) { var e, n, i, a, o = [], u = !0, f = !1; try { if (i = (t = t.call(r)).next, 0 === l) { if (Object(t) !== t) return; u = !1; } else for (; !(u = (e = i.call(t)).done) && (o.push(e.value), o.length !== l); u = !0); } catch (r) { f = !0, n = r; } finally { try { if (!u && null != (a = t.return) && (a = a.call(t), Object(a) !== a)) return; } finally { if (f) throw n; } } return o; } }
/* Mythology web page: constellation explorer with 2D canvas, 3D WebGL, importance sizing, pins and trail. */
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
    FAMILY_NAME = M.FAMILY_NAME,
    esc = M.esc,
    drawShape = M.drawShape;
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
  var FAM_RGB = {
    family: [0.894, 0.714, 0.357],
    conflict: [0.878, 0.416, 0.525],
    aid: [0.486, 0.776, 0.651],
    myth: [0.384, 0.702, 0.839],
    groups: [0.663, 0.722, 0.910],
    other: [0.576, 0.655, 0.722]
  };
  var TYPE_RGB = {
    god: [0.941, 0.753, 0.353],
    hero: [0.898, 0.478, 0.322],
    monster: [0.878, 0.416, 0.525],
    place: [0.384, 0.702, 0.839],
    myth: [0.486, 0.776, 0.651],
    group: [0.663, 0.722, 0.910]
  };
  var TYPE_SHORT = {
    god: 'GODS',
    hero: 'HEROES',
    monster: 'MONSTERS',
    place: 'PLACES',
    myth: 'MYTHS',
    group: 'GROUPS'
  };
  var FAM_ORDER = ['family', 'conflict', 'aid', 'myth', 'groups', 'other'];
  var PHASE_W = 680,
    LANE_H = 190,
    TOP = 78;
  var WORLD_W = PHASES.length * PHASE_W,
    WORLD_H = TOP + TYPE_ORDER.length * LANE_H;
  var LANE3D_DEPTH = 250,
    SPREAD3D = 155,
    PITCH3D = 0.50;
  var TRAIL_KEY = 'myth-web-trail-v1',
    MODE_KEY = 'myth-web-mode-v1';
  var $ = function $(id) {
    return document.getElementById(id);
  };
  var clamp = function clamp(v, a, b) {
    return Math.max(a, Math.min(b, v));
  };
  function hash(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return (h >>> 0) % 10007 / 10007;
  }
  var now = function now() {
    return window.performance && performance.now ? performance.now() : Date.now();
  };
  var impOf = function impOf(e) {
    return clamp((e.imp == null ? 10 : e.imp) / 100, 0, 1);
  };
  function nodeRadius(e) {
    // a steep curve: top names are big, minor names are small (about 9x from the smallest to Zeus)
    return 1.5 + 12.5 * Math.pow(impOf(e), 1.3);
  }
  function radiusScale2D(k) {
    return clamp(0.72 + k * 0.55, 0.72, 1.55);
  }

  /* ---- typed geometry (built once, reused for every frame) ---- */
  var N = ENTRIES.length;
  var IDX = new Map();
  ENTRIES.forEach(function (e, i) {
    return IDX.set(e.key, i);
  });
  var SORTED = ENTRIES.map(function (e, i) {
    return i;
  }).sort(function (a, b) {
    return M.globalOrder(ENTRIES[a]) - M.globalOrder(ENTRIES[b]);
  });
  var laneOf = Object.fromEntries(TYPE_ORDER.map(function (t, i) {
    return [t, i];
  }));
  var typeIdx = Object.fromEntries(TYPE_ORDER.map(function (t, i) {
    return [t, i];
  }));
  var wX = new Float32Array(N),
    wY2 = new Float32Array(N),
    wY3 = new Float32Array(N),
    wZ3 = new Float32Array(N);
  var rad = new Float32Array(N),
    impA = new Float32Array(N),
    rankA = new Int32Array(N),
    typeA = new Uint8Array(N),
    laneA = new Uint8Array(N);
  // 2D screen positions and 3D projections, reused each frame
  var sxA = new Float32Array(N),
    syA = new Float32Array(N);
  var projX = new Float32Array(N),
    projY = new Float32Array(N),
    projZ = new Float32Array(N),
    projR = new Float32Array(N);
  (function layout() {
    // Each (phase, lane) cell is a small grid: columns advance in mythic order, rows fill the lane.
    PHASES.forEach(function (ph, pi) {
      var list = SORTED.filter(function (i) {
        return ENTRIES[i].phase === ph.key;
      });
      var byLane = {};
      list.forEach(function (i) {
        var t = ENTRIES[i].type;
        (byLane[t] = byLane[t] || []).push(i);
      });
      var _loop = function _loop(t) {
        var arr = byLane[t],
          m = arr.length,
          li = laneOf[t];
        var cw = PHASE_W - 56,
          ch = LANE_H - 56;
        var rows = Math.max(1, Math.round(Math.sqrt(m * ch / cw)));
        var cols = Math.ceil(m / rows);
        var cellW = cw / cols,
          cellH = ch / rows;
        arr.forEach(function (i, r) {
          var e = ENTRIES[i];
          var col = Math.floor(r / rows),
            row = r % rows;
          var inCol = Math.min(rows, m - col * rows);
          var fx = (col + 0.5) / cols;
          var fy = (row + 0.5 + (rows - inCol) / 2) / rows;
          var jx = (hash(e.key + 'x') - 0.5) * Math.min(cellW * 0.4, 14);
          var jy = (hash(e.key + 'y') - 0.5) * Math.min(cellH * 0.4, 14);
          wX[i] = pi * PHASE_W + 28 + fx * cw + jx;
          wY2[i] = TOP + li * LANE_H + 28 + fy * ch + jy;
          wY3[i] = (fy - 0.5) * SPREAD3D + (hash(e.key + 'y') - 0.5) * 22 + jy * 0.5;
          wZ3[i] = (li - (TYPE_ORDER.length - 1) / 2) * LANE3D_DEPTH;
          impA[i] = impOf(e);
          rad[i] = nodeRadius(e);
          rankA[i] = e.rank || 9999;
          typeA[i] = typeIdx[t];
          laneA[i] = li;
        });
      };
      for (var t in byLane) {
        _loop(t);
      }
    });
  })();
  /* ---- three web layouts: cast (phase lanes, focused view), type zones, story order ---- */
  var ARRANGE_KEY = 'myth-web-arrange-v1';
  var LAYOUTS = {};
  var layoutBuildMs = {};
  var STORY = { stations: [], rest: [], stationOf: {} };
  (function buildStoryOrder() {
    var md = window.MYTHS, myths = md && md.myths, meta = md && md.meta;
    if (!myths || !meta || !meta.cycles) return;
    var seen = new Set();
    var linkRe = /\[\[([^\[\]|]+)(?:\|[^\[\]]*)?\]\]/g;
    meta.cycles.forEach(function (cy) {
      (cy.myths || []).forEach(function (mk) {
        var m = myths[mk];
        if (!m) return;
        var ks = [];
        var add = function (k) {
          if (typeof k === 'string' && BYKEY.has(k) && ks.indexOf(k) === -1) ks.push(k);
        };
        (m.sections || []).forEach(function (s) {
          var t = s.text || '', mt;
          linkRe.lastIndex = 0;
          while ((mt = linkRe.exec(t))) add(mt[1]);
        });
        (m.cast || []).forEach(function (c) {
          add(c[0]);
        });
        (m.lead || []).forEach(function (k) {
          add(k);
        });
        (m.places || []).forEach(function (k) {
          add(k);
        });
        (m.terms || []).forEach(function (t) {
          add(t && t[0]);
        });
        var fresh = [];
        ks.forEach(function (k) {
          if (!seen.has(k)) {
            seen.add(k);
            fresh.push(k);
            STORY.stationOf[k] = STORY.stations.length;
          }
        });
        STORY.stations.push({
          key: mk,
          name: BYKEY.get(mk) ? BYKEY.get(mk).title : mk,
          cycle: m.cycle || '',
          keys: fresh
        });
      });
    });
    SORTED.forEach(function (i) {
      if (!seen.has(ENTRIES[i].key)) STORY.rest.push(i);
    });
  })();
  function placeGrid(out, keys, x0, y0, w, h, seed) {
    var m = keys.length;
    if (!m || w <= 0 || h <= 0) return;
    var rows = Math.max(1, Math.round(Math.sqrt(m * h / w)));
    var cols = Math.ceil(m / rows);
    var cellW = w / cols, cellH = h / rows;
    for (var r = 0; r < m; r++) {
      var i = keys[r], e = ENTRIES[i];
      var col = Math.floor(r / rows), row = r % rows;
      var inCol = Math.min(rows, m - col * rows);
      var fx = (col + 0.5) / cols;
      var fy = (row + 0.5 + (rows - inCol) / 2) / rows;
      var jx = (hash(e.key + (seed || 'x')) - 0.5) * Math.min(cellW * 0.3, 10);
      var jy = (hash(e.key + 'y') - 0.5) * Math.min(cellH * 0.3, 10);
      out.x[i] = x0 + fx * w + jx;
      out.y2[i] = y0 + fy * h + jy;
    }
  }
  (function buildTypeLayout() {
    var t0 = now();
    var ZW = 1400, ZH = 1080, HDR = 56, PAD = 22, COLS = 3;
    var LW = COLS * ZW, LH = Math.ceil(TYPE_ORDER.length / COLS) * ZH;
    var o = { x: new Float32Array(N), y2: new Float32Array(N), y3: new Float32Array(N), z3: new Float32Array(N), LW: LW, LH: LH, LD: 380, LH3: 40, zones: [] };
    TYPE_ORDER.forEach(function (t, ti) {
      var col = ti % COLS, row = Math.floor(ti / COLS);
      var bx = col * ZW + 12, by = row * ZH + 12, bw = ZW - 24, bh = ZH - 24;
      var keys = [];
      SORTED.forEach(function (i) {
        if (ENTRIES[i].type === t) keys.push(i);
      });
      o.zones.push({ kind: 'type', type: t, name: (M.typeName(t) || t).toUpperCase(), short: TYPE_SHORT[t] || String(t).toUpperCase(), count: keys.length, x: bx, y: by, w: bw, h: bh });
      placeGrid(o, keys, bx + PAD, by + HDR, bw - 2 * PAD, bh - HDR - PAD, 'tx');
    });
    // 3D: the same six zones become terraced blocks. The back row (gods, heroes, monsters) is
    // set back in depth and raised; the front row (places, myths, groups) sits lower and nearer.
    // Nodes spread across x, the depth of their block, and a height range above the block.
    var ZD = 880,
      slab = 110;
    var byType = {};
    o.zones.forEach(function (z) {
      var back = z.y < ZH - 1;
      var zc = back ? -500 : 500;
      var baseY = back ? 230 : 0;
      byType[z.type] = { z0: zc - ZD / 2, z1: zc + ZD / 2, baseY: baseY, by: z.y, bh: z.h };
      z.z0 = zc - ZD / 2;
      z.z1 = zc + ZD / 2;
      z.baseY = baseY;
    });
    o.zones3 = o.zones.map(function (z) {
      return { kind: 'type', type: z.type, name: z.name, short: z.short, count: z.count, row: z.y > ZH - 1 ? 0 : 1, x0: z.x, x1: z.x + z.w, y0: z.baseY - slab, y1: z.baseY, z0: z.z0, z1: z.z1 };
    });
    for (var i = 0; i < N; i++) {
      var bt = byType[ENTRIES[i].type];
      var fy = clamp((o.y2[i] - bt.by) / bt.bh, 0, 1);
      o.z3[i] = bt.z0 + 40 + fy * (ZD - 80);
      o.y3[i] = bt.baseY + 26 + hash(ENTRIES[i].key + 'h') * 120;
    }
    o.LD = 1920;
    o.LH3 = 400;
    o.CY = 190;
    o.CZ = 0;
    LAYOUTS.type = o;
    layoutBuildMs.type = +(now() - t0).toFixed(2);
  })();
  (function buildStoryLayout() {
    var t0 = now();
    var SPC = 22, SW = 320, SH = 380, HDR = 70, PAD = 12;
    var sts = STORY.stations, nS = sts.length;
    var rows = Math.max(1, Math.ceil(nS / SPC));
    var LW = SPC * SW;
    var restN = STORY.rest.length;
    var restCols = Math.max(1, Math.round(Math.sqrt(Math.max(1, restN) * LW / 900)));
    var restRows = Math.max(1, Math.ceil(restN / restCols));
    var restH = 58 + restRows * 42 + 14;
    var restY = rows * SH + 8;
    var LH = restY + restH + 12;
    var o = { x: new Float32Array(N), y2: new Float32Array(N), y3: new Float32Array(N), z3: new Float32Array(N), LW: LW, LH: LH, LD: LH, LH3: 40, zones: [] };
    sts.forEach(function (st, idx) {
      var col = idx % SPC, row = Math.floor(idx / SPC);
      var bx = col * SW + 4, by = row * SH + 4, bw = SW - 8, bh = SH - 8;
      o.zones.push({ kind: 'station', index: idx + 1, key: st.key, name: st.name, cycle: st.cycle, count: st.keys.length, x: bx, y: by, w: bw, h: bh, row: row });
      placeGrid(o, st.keys.map(function (k) {
        return IDX.get(k);
      }).filter(function (i) {
        return i !== undefined;
      }), bx + PAD, by + HDR, bw - 2 * PAD, bh - HDR - PAD, 'sx' + idx);
    });
    placeGrid(o, STORY.rest, 24, restY + 8 + 50, LW - 48, restH - 58, 'rx');
    o.zones.push({ kind: 'rest', name: 'Not in any myth', count: restN, x: 16, y: restY, w: LW - 32, h: restH });
    // 3D: each row of stations is a terrace that steps back in depth and rises. Stations keep
    // their x and spread over depth within their block; nodes also sit at different heights.
    // The "not in any myth" band becomes a raised block behind the last row.
    var ROW_Z = 330,
      ROW_Y = 75,
      BZ = 250,
      slabS = 64;
    var stZ = {};
    var o3 = [];
    o.zones.forEach(function (z) {
      if (z.kind === 'station') {
        var row = z.row || 0;
        var zc = 1155 - row * ROW_Z;
        var baseY = row * ROW_Y;
        stZ[z.index] = { zc: zc, baseY: baseY, by: z.y, bh: z.h };
        o3.push({ kind: 'station', index: z.index, name: z.name, row: row, count: z.count, x0: z.x, x1: z.x + z.w, y0: baseY - slabS, y1: baseY, z0: zc - BZ / 2, z1: zc + BZ / 2 });
      } else {
        z.restZ = -1590;
        z.restBase = 600;
        o3.push({ kind: 'rest', name: z.name, count: z.count, x0: z.x, x1: z.x + z.w, y0: 600 - slabS, y1: 600, z0: -1850, z1: -1330 });
      }
    });
    o.zones3 = o3;
    var restZone = o.zones[o.zones.length - 1];
    for (var i = 0; i < N; i++) {
      var si = STORY.stationOf[ENTRIES[i].key];
      if (si === undefined) {
        var fr = clamp((o.y2[i] - restZone.y) / restZone.h, 0, 1);
        o.z3[i] = restZone.restZ + (fr - 0.5) * 440;
        o.y3[i] = restZone.restBase + 28 + hash(ENTRIES[i].key + 'sh') * 96;
      } else {
        var st = stZ[si + 1];
        var fs = clamp((o.y2[i] - st.by) / st.bh, 0, 1);
        o.z3[i] = st.zc + (fs - 0.5) * 230;
        o.y3[i] = st.baseY + 26 + hash(ENTRIES[i].key + 'sh') * 90;
      }
    }
    o.LD = 3150;
    o.LH3 = 760;
    o.CY = 340;
    o.CZ = -280;
    LAYOUTS.story = o;
    layoutBuildMs.story = +(now() - t0).toFixed(2);
  })();
  LAYOUTS.cast = { x: wX.slice(), y2: wY2.slice(), y3: wY3.slice(), z3: wZ3.slice(), LW: WORLD_W, LH: WORLD_H, LD: (TYPE_ORDER.length - 1) * LANE3D_DEPTH, LH3: SPREAD3D, zones: null, zones3: null, CY: 0, CZ: 0 };
  // flat edge list for fast loops
  var EA = new Uint16Array(EDGES.length),
    EB = new Uint16Array(EDGES.length),
    ER = new Uint16Array(EDGES.length);
  var FAMILY_IDX = Object.fromEntries(FAM_ORDER.map(function (f, i) {
    return [f, i];
  }));
  EDGES.forEach(function (_ref, i) {
    var _ref2 = _slicedToArray(_ref, 3),
      a = _ref2[0],
      b = _ref2[1],
      rel = _ref2[2];
    EA[i] = IDX.get(a);
    EB[i] = IDX.get(b);
    var info = RELS[rel] || {
      family: 'other'
    };
    ER[i] = FAMILY_IDX[info.family] || 0;
  });
  EDGES.forEach(function (_ref3, i) {
    var _ref4 = _slicedToArray(_ref3, 3),
      a = _ref4[0],
      b = _ref4[1],
      rel = _ref4[2];
    if (EA[i] === undefined || EB[i] === undefined) {
      EA[i] = 0;
      EB[i] = 0;
    }
  });

  /* ---- state ---- */
  var state = {
    types: new Set(TYPE_ORDER),
    phase: 'all',
    group: 'all',
    fams: new Set(FAM_ORDER),
    sel: null,
    hover: null,
    mode: '2d',
    visible: new Set(),
    focus: null,
    focusLabel: '',
    arrange: 'type',
    cur: 'cast',
    LW: WORLD_W,
    LH: WORLD_H,
    LD: (TYPE_ORDER.length - 1) * LANE3D_DEPTH,
    LH3: SPREAD3D,
    CY: 0,
    CZ: 0,
    zones: null,
    zones3: null,
    shown: false,
    visArr: new Uint8Array(N),
    cam2: {
      k: 1,
      x: 0,
      y: 0
    },
    cam3: {
      tx: WORLD_W / 2,
      ty: 0,
      tz: 0,
      dist: 1,
      yaw: 0,
      pitch: PITCH3D
    },
    W: 0,
    H: 0,
    dpr: 1,
    needDraw: false,
    raf: 0,
    labels: [],
    glOK: false,
    glEdgesDirty: true,
    glNodesDirty: true
  };
  var perf = {
    initMs: 0,
    draws: 0,
    drawMsSum: 0,
    lastDrawMs: 0,
    lastLabels: 0,
    lastLabelRects: [],
    arrangeMs: 0,
    layoutMs: layoutBuildMs,
    mode: '2d'
  };
  var homeHTML = '',
    lastOpenAt = -1e9;

  /* ---- trail (pins) ---- */
  var trail = {
    name: '',
    pins: []
  };
  try {
    var t = JSON.parse(localStorage.getItem(TRAIL_KEY) || 'null');
    if (t && Array.isArray(t.pins)) {
      trail.pins = t.pins.filter(function (k) {
        return BYKEY.has(k);
      });
      trail.name = typeof t.name === 'string' ? t.name.slice(0, 80) : '';
    }
  } catch (e) {}
  var pinNo = new Map();
  var trailEdges = []; // [keyA, keyB, label] for pinned pairs that share a link
  function isPinned(key) {
    return trail.pins.indexOf(key) !== -1;
  }
  function saveTrail() {
    try {
      localStorage.setItem(TRAIL_KEY, JSON.stringify(trail));
    } catch (e) {}
  }
  function linksBetween(a, b) {
    var out = [];
    var _iterator = _createForOfIteratorHelper(NB.get(a) || []),
      _step;
    try {
      for (_iterator.s(); !(_step = _iterator.n()).done;) {
        var n = _step.value;
        if (n.key === b) {
          var r = RELS[n.rel] || {
            out: n.rel,
            in: n.rel
          };
          var label = n.dir === 1 ? r.out : r.in;
          if (out.indexOf(label) === -1) out.push(label);
        }
      }
    } catch (err) {
      _iterator.e(err);
    } finally {
      _iterator.f();
    }
    return out;
  }
  function rebuildTrail() {
    pinNo.clear();
    trailEdges = [];
    trail.pins.forEach(function (k, i) {
      return pinNo.set(k, i + 1);
    });
    for (var i = 0; i < trail.pins.length; i++) for (var j = i + 1; j < trail.pins.length; j++) {
      var a = trail.pins[i],
        b = trail.pins[j];
      if (!BYKEY.has(a) || !BYKEY.has(b)) continue;
      var labels = linksBetween(a, b);
      if (labels.length) trailEdges.push([a, b]);
    }
    if (typeof renderTrailTray === 'function') renderTrailTray();
    if (typeof updatePinButton === 'function') updatePinButton();
    if (typeof glNodesDirty === 'function') glNodesDirty();
    requestDraw();
  }
  function trailChanged() {
    rebuildTrail();
    saveTrail();
  }
  function pinToggle(key) {
    if (!BYKEY.has(key)) return;
    var i = trail.pins.indexOf(key);
    if (i === -1) trail.pins.push(key);else trail.pins.splice(i, 1);
    trailChanged();
    if (i === -1) {
      var b = $('trailBody'),
        _t = $('trailToggle');
      if (b && b.hidden) {
        b.hidden = false;
        _t.setAttribute('aria-expanded', 'true');
      }
    }
  }
  function pinMove(i, dir) {
    var j = i + dir;
    if (i < 0 || j < 0 || i >= trail.pins.length || j >= trail.pins.length) return;
    var t = trail.pins[i];
    trail.pins[i] = trail.pins[j];
    trail.pins[j] = t;
    trailChanged();
  }
  function pinClear() {
    if (!trail.pins.length) return;
    trail.pins = [];
    trailChanged();
  }

  /* ---- filters ---- */
  function visibleKey(i) {
    var e = ENTRIES[i];
    return (!state.focus || state.focus.has(e.key)) && state.types.has(e.type) && (state.phase === 'all' || e.phase === state.phase) && (state.group === 'all' || e.group === state.group);
  }
  /* ---- layout switch: organized by type or story order (full web only) ---- */
  function syncArrangeUI() {
    var sw = $('arrangeSwitch');
    if (sw) sw.hidden = !!state.focus;
    var bt = $('arrangeType'), bs = $('arrangeStory');
    if (bt) bt.setAttribute('aria-pressed', state.arrange === 'type' ? 'true' : 'false');
    if (bs) bs.setAttribute('aria-pressed', state.arrange === 'story' ? 'true' : 'false');
  }
  function applyLayout(name) {
    var L = LAYOUTS[name] || LAYOUTS.type;
    if (!L) return;
    for (var i = 0; i < N; i++) {
      wX[i] = L.x[i];
      wY2[i] = L.y2[i];
      wY3[i] = L.y3[i];
      wZ3[i] = L.z3[i];
    }
    state.cur = LAYOUTS[name] ? name : 'type';
    state.LW = L.LW;
    state.LH = L.LH;
    state.LD = L.LD;
    state.LH3 = L.LH3;
    state.CY = L.CY || 0;
    state.CZ = L.CZ || 0;
    state.zones = L.zones;
    state.zones3 = L.zones3 || null;
    state.glNodesDirty = true;
    state.glEdgesDirty = true;
    syncArrangeUI();
    requestDraw();
  }
  function setArrange(a) {
    a = a === 'story' ? 'story' : 'type';
    var t0 = now();
    state.arrange = a;
    try {
      localStorage.setItem(ARRANGE_KEY, a);
    } catch (e) {}
    if (state.focus) {
      syncArrangeUI();
      return;
    }
    applyLayout(a);
    resetView();
    perf.arrangeMs = +(now() - t0).toFixed(2);
  }
  /* ---- cast focus (the web entered from a myth or a figure) ---- */
  function updateFocusBar() {
    var bar = $('focusBar'),
      lab = $('focusLabel');
    if (!bar || !lab) return;
    if (state.focus) {
      bar.hidden = false;
      lab.textContent = state.focusLabel || state.focus.size + ' entries';
    } else bar.hidden = true;
    syncArrangeUI();
  }
  function focusKeys(keys, label) {
    var set = new Set();
    (keys || []).forEach(function (k) {
      if (BYKEY.has(k)) set.add(k);
    });
    if (!set.size) {
      widen();
      return;
    }
    state.focus = set;
    state.focusLabel = label || '';
    applyLayout('cast');
    updateFocusBar();
    refreshVisible();
    fitFocus();
  }
  function widen() {
    state.focus = null;
    state.focusLabel = '';
    applyLayout(state.arrange);
    updateFocusBar();
    refreshVisible();
    resetView();
  }
  function showWeb() {
    var first = !state.shown;
    state.shown = true;
    resizeCanvases();
    if (state.focus) fitFocus();
    else if (first) resetView();
    updateZoomLabel();
    requestDraw();
  }
  /* Fit the view to the focused entries so a small cast fills the map. */
  function fitFocus() {
    if (!state.focus) {
      resetView();
      return;
    }
    var minX = Infinity,
      minY = Infinity,
      minY3 = Infinity,
      minZ = Infinity,
      maxX = -Infinity,
      maxY = -Infinity,
      maxY3 = -Infinity,
      maxZ = -Infinity,
      n = 0;
    for (var i = 0; i < N; i++) {
      if (state.visArr[i] !== 1) continue;
      n++;
      minX = Math.min(minX, wX[i]);
      maxX = Math.max(maxX, wX[i]);
      minY = Math.min(minY, wY2[i]);
      maxY = Math.max(maxY, wY2[i]);
      minY3 = Math.min(minY3, wY3[i]);
      maxY3 = Math.max(maxY3, wY3[i]);
      minZ = Math.min(minZ, wZ3[i]);
      maxZ = Math.max(maxZ, wZ3[i]);
    }
    if (!n || !isFinite(minX) || state.W < 10 || state.H < 10) {
      resetView();
      return;
    }
    if (state.mode === '3d') {
      var aspect = Math.max(0.3, state.W / state.H),
        tanH = FOV_T * aspect;
      var spanX = Math.max(maxX - minX, 160) + 180,
        spanY = Math.max(maxY3 - minY3, 120) + 180,
        spanZ = Math.max(maxZ - minZ, 120) + 180;
      var fit = fitDist3D();
      state.cam3.tx = (minX + maxX) / 2;
      state.cam3.ty = (minY3 + maxY3) / 2;
      state.cam3.tz = (minZ + maxZ) / 2;
      state.cam3.yaw = 0;
      state.cam3.pitch = PITCH3D;
      state.cam3.dist = clamp(Math.max(spanX / (2 * tanH), spanY / (2 * FOV_T), spanZ / (2 * tanH)) * 1.3, 90, fit * 4.5);
      updateZoomLabel();
      requestDraw();
      return;
    }
    var pad = 110;
    var w = Math.max(maxX - minX, 160) + pad * 2,
      h = Math.max(maxY - minY, 140) + pad * 2;
    var k = clamp(Math.min(state.W / w, state.H / h), fitK2D() * 0.7, 9);
    state.cam2.k = k;
    state.cam2.x = (minX + maxX) / 2 - state.W / (2 * k);
    state.cam2.y = (minY + maxY) / 2 - state.H / (2 * k);
    updateZoomLabel();
    requestDraw();
  }
  function refreshVisible() {
    state.visible = new Set();
    for (var i = 0; i < N; i++) {
      var on = visibleKey(i) ? 1 : 0;
      state.visArr[i] = on;
      if (on) state.visible.add(ENTRIES[i].key);
    }
    if (state.sel && !state.visible.has(state.sel)) _select(null, false);
    if (state.hover && !state.visible.has(state.hover)) state.hover = null;
    $('stageEmpty').hidden = state.visible.size > 0;
    updateStats();
    renderList();
    refreshPrint();
    state.glNodesDirty = true;
    state.glEdgesDirty = true;
    requestDraw();
  }
  function neighborIdx(key) {
    var out = [];
    var _iterator2 = _createForOfIteratorHelper(NB.get(key) || []),
      _step2;
    try {
      for (_iterator2.s(); !(_step2 = _iterator2.n()).done;) {
        var n = _step2.value;
        var i = IDX.get(n.key);
        if (i !== undefined) out.push([i, n]);
      }
    } catch (err) {
      _iterator2.e(err);
    } finally {
      _iterator2.f();
    }
    return out;
  }

  /* ---- labels: importance order, budget grows with zoom ---- */
  function labelBudget(zoomRatio) {
    if (zoomRatio <= 1.12) return 12;
    return Math.round(12 * Math.pow(zoomRatio / 1.12, 2.5));
  }
  function maxLabelsFor(budget) {
    return Math.min(80, 14 + Math.round(budget * 0.5));
  }
  /* true when a label box touches a dot circle (xs, ys, rs are dot centres and radii, pad = gap) */
  function rectHitsDots(rect, xs, ys, rs) {
    for (var i = 0; i < xs.length; i++) {
      var cx = xs[i],
        cy = ys[i],
        r = rs[i];
      if (cx < rect.x - r || cx > rect.x + rect.w + r || cy < rect.y - r || cy > rect.y + rect.h + r) continue;
      var nx = cx < rect.x ? rect.x : cx > rect.x + rect.w ? rect.x + rect.w : cx;
      var ny = cy < rect.y ? rect.y : cy > rect.y + rect.h ? rect.y + rect.h : cy;
      var dx = cx - nx,
        dy = cy - ny;
      if (dx * dx + dy * dy < r * r) return true;
    }
    return false;
  }
  /**
   * Draw labels on a 2D context. get(i) returns {x, y, r, on} in screen pixels for entry index i.
   */
  function drawLabels(ctx, get, zoomRatio, topStrip, W, H) {
    var budget = labelBudget(zoomRatio);
    var pinned = pinNo;
    var sel = state.sel,
      hov = state.hover;
    // While an entry is selected, only that entry and its direct connections may show names.
    var selSet = null;
    if (sel) {
      selSet = new Set();
      selSet.add(sel);
      neighborIdx(sel).forEach(function (ref) {
        var i = ref[0];
        if (state.visArr[i] === 1) selSet.add(ENTRIES[i].key);
      });
    }
    var must = new Set();
    if (sel) {
      must.add(sel);
      selSet.forEach(function (k) {
        must.add(k);
      });
    }
    if (hov && (!selSet || selSet.has(hov))) must.add(hov);
    var _iterator3 = _createForOfIteratorHelper(trail.pins),
      _step3;
    try {
      for (_iterator3.s(); !(_step3 = _iterator3.n()).done;) {
        var k = _step3.value;
        if (!selSet || selSet.has(k)) must.add(k);
      }
    } catch (err) {
      _iterator3.e(err);
    } finally {
      _iterator3.f();
    }
    var cand = [];
    for (var i = 0; i < N; i++) {
      var e = ENTRIES[i],
        key = e.key,
        on = state.visArr[i] === 1;
      var isP = pinned.has(key);
      if (selSet) {
        if (!on || !selSet.has(key)) continue;
      } else if (!on && !isP) continue;
      var isMust = must.has(key);
      if (!selSet && !isMust && rankA[i] > budget) continue;
      var p = get(i);
      if (!p.on && !isMust) continue;
      if (p.x < -40 || p.x > W + 40 || p.y < topStrip || p.y > H + 10) continue;
      cand.push({
        key: key,
        i: i,
        p: p,
        isMust: isMust,
        pr: key === sel ? -1 : pinned.has(key) ? 0 : isMust ? 1 : 2,
        force: selSet ? key === sel : isMust,
        rank: rankA[i]
      });
    }
    cand.sort(function (a, b) {
      return a.pr - b.pr || a.rank - b.rank || (a.key < b.key ? -1 : 1);
    });
    var placed = [];
    var maxL = selSet ? 90 : maxLabelsFor(budget) + trail.pins.length;
    var count = 0;
    var labels = [];
    // dots on screen: a label prefers a spot that covers no dot, and never covers a named dot
    var ox = [],
      oy = [],
      orr = [],
      nx = [],
      ny = [],
      nr = [];
    var namedKeys = new Set();
    for (var _n = 0; _n < cand.length && _n < maxL + 12; _n++) namedKeys.add(cand[_n].key);
    for (var _d = 0; _d < N; _d++) {
      var _dk = ENTRIES[_d].key,
        _vis = state.visArr[_d] === 1;
      if (!_vis && !pinNo.has(_dk)) continue;
      var _dp = get(_d);
      if (!_dp || !(_dp.r > 0) || !_dp.on) continue;
      if (_dp.x < -20 || _dp.x > W + 20 || _dp.y < topStrip - 20 || _dp.y > H + 20) continue;
      ox.push(_dp.x);
      oy.push(_dp.y);
      orr.push(_dp.r + 1);
      if (namedKeys.has(_dk)) {
        nx.push(_dp.x);
        ny.push(_dp.y);
        nr.push(_dp.r + 1.5);
      }
    }
    for (    var _i = 0, _cand = cand; _i < _cand.length; _i++) {
      var c = _cand[_i];
      if (count >= maxL && !c.force) continue;
      var _e = BYKEY.get(c.key),
        r = c.p.r,
        px = c.p.x,
        py = c.p.y;
      var big = c.rank <= 24;
      ctx.font = (big ? '600 13px ' : '600 12px ') + 'Candara, "Segoe UI", sans-serif';
      var tw = ctx.measureText(M.dispName(_e)).width,
        th = 15;
      // try the preferred spot first, then other sides, so close major names both keep a label
      var tries = [[px + r + 6, py - r - 4], [px + r + 6, py + r + 6], [px - r - 6 - tw, py - r - 4], [px - r - 6 - tw, py + r + 6], [px - tw / 2, py - r - 14], [px - tw / 2, py + r + 10], [px + r + 6, py + 4], [px - r - 6 - tw, py + 4], [px + r + 10, py - r - 18], [px + r + 10, py + r + 20], [px - r - 10 - tw, py - r - 18], [px - r - 10 - tw, py + r + 20], [px - tw / 2, py - r - 30], [px - tw / 2, py + r + 26]];
      var chosen = null,
        freeDot = null,
        freeNamed = null;
      for (var _t2 = 0; _t2 < tries.length; _t2++) {
        var tx = tries[_t2][0],
          ty = tries[_t2][1];
        var rect = {
          x: tx - 3,
          y: ty - 8.5,
          w: tw + 6,
          h: th
        };
        if (rect.x < 2 || rect.x + rect.w > W - 4 || rect.y < topStrip + 2 || rect.y + rect.h > H - 2) continue;
        var hit = false;
        var _iterator4 = _createForOfIteratorHelper(placed),
          _step4;
        try {
          for (_iterator4.s(); !(_step4 = _iterator4.n()).done;) {
            var q = _step4.value;
            if (rect.x < q.x + q.w && rect.x + rect.w > q.x && rect.y < q.y + q.h && rect.y + rect.h > q.y) {
              hit = true;
              break;
            }
          }
        } catch (err) {
          _iterator4.e(err);
        } finally {
          _iterator4.f();
        }
        if (hit) continue;
        var candBox = {
          tx: tx,
          ty: ty,
          rect: rect
        };
        if (!rectHitsDots(rect, ox, oy, orr)) {
          chosen = candBox;
          break;
        }
        if (!freeNamed && !rectHitsDots(rect, nx, ny, nr)) freeNamed = candBox;
        if (!freeDot) freeDot = candBox;
      }
      if (!chosen) chosen = freeNamed;
      if (!chosen) {
        if (!c.force) continue;
        chosen = freeDot;
      }
      if (!chosen) {
        var _tx = px + r + 6,
          _ty = py - r - 4;
        chosen = {
          tx: _tx,
          ty: _ty,
          rect: {
            x: _tx - 3,
            y: _ty - 8.5,
            w: tw + 6,
            h: th
          }
        };
      }
      placed.push(chosen.rect);
      count++;
      labels.push(c.key);
      var color = pinned.has(c.key) ? '#f6d68c' : c.key === sel || c.key === hov ? '#fff3d6' : c.isMust ? '#f4ecdc' : 'rgba(244,236,220,0.93)';
      ctx.textBaseline = 'middle';
      ctx.textAlign = 'left';
      ctx.lineJoin = 'round';
      ctx.lineWidth = 3.2;
      ctx.strokeStyle = 'rgba(7,17,27,0.94)';
      ctx.strokeText(M.dispName(_e), chosen.tx, chosen.ty);
      ctx.fillStyle = color;
      ctx.fillText(M.dispName(_e), chosen.tx, chosen.ty);
    }
    perf.lastLabels = labels.length;
    perf.lastLabelRects = placed.slice();
    return labels;
  }
  /* ---- 2D view ---- */
  var canvas2d = $('stage'),
    ctx2d = canvas2d.getContext('2d');
  var LANE_LABEL_SHORT = {
    god: 'GODS',
    hero: 'HEROES',
    monster: 'MONSTERS',
    place: 'PLACES',
    myth: 'MYTHS',
    group: 'GROUPS'
  };
  function fitK2D() {
    var availH = Math.max(60, state.H - 46);
    return Math.min(state.W / state.LW, availH / state.LH) * 0.96;
  }
  function zoomRatio2D() {
    return state.cam2.k / fitK2D();
  }
  function setFitCam2D() {
    var k = fitK2D(),
      availH = Math.max(60, state.H - 46);
    state.cam2.k = k;
    state.cam2.x = (state.LW - state.W / k) / 2;
    state.cam2.y = -(46 + (availH - state.LH * k) / 2) / k;
  }
  function fit2D() {
    setFitCam2D();
    updateZoomLabel();
    requestDraw();
  }
  function center2D(key, k) {
    var i = IDX.get(key);
    if (i === undefined) return;
    state.cam2.k = clamp(k || Math.max(state.cam2.k, 1.3), fitK2D() * 0.7, 9);
    state.cam2.x = wX[i] - state.W / (2 * state.cam2.k);
    state.cam2.y = wY2[i] - state.H / (2 * state.cam2.k);
    updateZoomLabel();
    requestDraw();
  }
  function zoomAt2D(factor, sx, sy) {
    var c = state.cam2,
      k0 = fitK2D() * 0.7,
      k1 = Math.max(9, k0);
    var k2 = clamp(c.k * factor, k0, k1);
    var wx = c.x + sx / c.k,
      wy = c.y + sy / c.k;
    c.k = k2;
    c.x = wx - sx / k2;
    c.y = wy - sy / k2;
    updateZoomLabel();
    requestDraw();
  }
  function hit2D(x, y) {
    var c = state.cam2,
      k = c.k,
      sF = radiusScale2D(k);
    var best = null,
      bd = Math.pow(16, 2);
    for (var i = 0; i < N; i++) {
      var key = ENTRIES[i].key,
        on = state.visArr[i] === 1;
      if (!on && !pinNo.has(key)) continue;
      var px = (wX[i] - c.x) * k,
        py = (wY2[i] - c.y) * k;
      var dx = px - x,
        dy = py - y,
        d = dx * dx + dy * dy;
      var reach = Math.max(bd, Math.pow(rad[i] * sF + 5, 2));
      if (d <= reach && (best === null || d < bd)) {
        bd = d;
        best = key;
      }
    }
    return best;
  }
  function drawHeadersCast2D(ctx, W, H) {
    var c = state.cam2,
      k = c.k;
    ctx.save();
    ctx.fillStyle = 'rgba(7,17,27,0.80)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(228,182,91,0.25)';
    ctx.beginPath();
    ctx.moveTo(0, 46.5);
    ctx.lineTo(W, 46.5);
    ctx.stroke();
    for (var pi = 0; pi < PHASES.length; pi++) {
      var ph = PHASES[pi];
      var x0 = (pi * PHASE_W - c.x) * k,
        x1 = ((pi + 1) * PHASE_W - c.x) * k;
      var vx0 = Math.max(x0, 0),
        vx1 = Math.min(x1, W),
        vw = vx1 - vx0;
      if (vw < 70) continue;
      var narrow = vw < 200,
        pad = narrow ? 6 : 12;
      ctx.save();
      ctx.beginPath();
      ctx.rect(vx0, 0, vw, 46);
      ctx.clip();
      ctx.textBaseline = 'top';
      ctx.textAlign = 'left';
      ctx.font = (narrow ? '600 12px ' : '600 14px ') + 'Baskerville, Georgia, serif';
      ctx.fillStyle = 'rgba(246,214,140,0.96)';
      ctx.fillText(ph.name, vx0 + pad, narrow ? 9 : 7);
      if (!narrow) {
        ctx.font = '11px Candara, "Segoe UI", sans-serif';
        ctx.fillStyle = 'rgba(163,184,201,0.9)';
        ctx.fillText('Phase ' + (pi + 1) + ' of 6 · ' + ph.era, vx0 + 12, 26);
      }
      ctx.restore();
    }
    // lane plates (screen-fixed on the left)
    for (var li = 0; li < TYPE_ORDER.length; li++) {
      var _t3 = TYPE_ORDER[li];
      var y0 = (TOP + li * LANE_H - c.y) * k,
        y1 = (TOP + (li + 1) * LANE_H - c.y) * k;
      if (y1 < 46 || y0 > H || y1 - y0 < 26) continue;
      var ty = Math.max(y0, 46) + 6;
      ctx.globalAlpha = 0.92;
      ctx.fillStyle = 'rgba(7,17,27,0.75)';
      ctx.fillRect(6, ty - 2, 96, 19);
      ctx.globalAlpha = 1;
      ctx.fillStyle = TYPE_COLOR[_t3];
      ctx.beginPath();
      ctx.arc(14, ty + 7, 4, 0, Math.PI * 2);
      ctx.fill();
      ctx.font = '600 11px Candara, "Segoe UI", sans-serif';
      ctx.textBaseline = 'top';
      ctx.textAlign = 'left';
      ctx.fillStyle = 'rgba(215,210,194,0.95)';
      ctx.fillText(LANE_LABEL_SHORT[_t3], 23, ty + 1);
    }
    ctx.restore();
  }
  function drawPanels2D(ctx, W, H, c, k) {
    var zones = state.zones || [];
    for (var i = 0; i < zones.length; i++) {
      var z = zones[i];
      var sx = (z.x - c.x) * k,
        sy = (z.y - c.y) * k,
        sw = z.w * k,
        sh = z.h * k;
      if (sx + sw < 0 || sx > W || sy + sh < 0 || sy > H) continue;
      ctx.save();
      if (z.kind === 'type') {
        ctx.globalAlpha = 0.07;
        ctx.fillStyle = TYPE_COLOR[z.type] || '#fff';
        ctx.fillRect(sx, sy, sw, sh);
        ctx.globalAlpha = 0.18;
        ctx.fillRect(sx, sy, sw, Math.min(sh, 52 * k));
        ctx.globalAlpha = 0.55;
        ctx.strokeStyle = TYPE_COLOR[z.type] || '#fff';
        ctx.lineWidth = 1.4;
        ctx.strokeRect(Math.round(sx) + 0.5, Math.round(sy) + 0.5, Math.max(1, Math.round(sw) - 1), Math.max(1, Math.round(sh) - 1));
      } else if (z.kind === 'rest') {
        ctx.globalAlpha = 0.10;
        ctx.fillStyle = '#e4b65b';
        ctx.fillRect(sx, sy, sw, sh);
        ctx.globalAlpha = 0.6;
        ctx.strokeStyle = 'rgba(228,182,91,0.85)';
        ctx.lineWidth = 1.4;
        ctx.setLineDash([6, 5]);
        ctx.strokeRect(Math.round(sx) + 0.5, Math.round(sy) + 0.5, Math.max(1, Math.round(sw) - 1), Math.max(1, Math.round(sh) - 1));
        ctx.setLineDash([]);
      } else {
        var even = (z.row || 0) % 2 === 0;
        ctx.globalAlpha = even ? 0.30 : 0.18;
        ctx.fillStyle = even ? '#163149' : '#0a1928';
        ctx.fillRect(sx, sy, sw, sh);
        ctx.globalAlpha = 0.4;
        ctx.strokeStyle = 'rgba(126,168,200,0.5)';
        ctx.lineWidth = 1;
        ctx.strokeRect(Math.round(sx) + 0.5, Math.round(sy) + 0.5, Math.max(1, Math.round(sw) - 1), Math.max(1, Math.round(sh) - 1));
      }
      ctx.restore();
    }
  }
  function drawZoneLabel2D(ctx, z, c, k, W, H) {
    var sx = (z.x - c.x) * k,
      sy = (z.y - c.y) * k,
      sw = z.w * k,
      sh = z.h * k;
    var x0 = Math.max(sx, 0),
      x1 = Math.min(sx + sw, W),
      y0 = Math.max(sy, 46),
      y1 = Math.min(sy + sh, H);
    if (x1 - x0 < 2 || y1 - y0 < 2) return;
    ctx.save();
    ctx.beginPath();
    ctx.rect(x0, y0, x1 - x0, y1 - y0);
    ctx.clip();
    ctx.textBaseline = 'top';
    ctx.textAlign = 'left';
    ctx.lineWidth = 3;
    ctx.strokeStyle = 'rgba(7,17,27,0.90)';
    if (z.kind === 'type') {
      var narrowZ = sw < 230;
      var base = narrowZ && z.short ? z.short : z.name;
      ctx.font = '700 ' + (narrowZ ? 11 : 12) + 'px Candara, "Segoe UI", sans-serif';
      var lt = sw < 80 ? base : base + '  \u00b7  ' + z.count;
      var lx = x0 + (narrowZ ? 6 : 10),
        ly = y0 + (narrowZ ? 5 : 7);
      ctx.strokeText(lt, lx, ly);
      ctx.fillStyle = TYPE_COLOR[z.type] || '#f4ecdc';
      ctx.fillText(lt, lx, ly);
    } else if (z.kind === 'rest') {
      if (sw < 90) {
        ctx.restore();
        return;
      }
      ctx.font = '700 12px Candara, "Segoe UI", sans-serif';
      var rt = 'NOT IN ANY MYTH  \u00b7  ' + z.count + ' entries';
      var rx = x0 + 12,
        ry = y0 + 8;
      ctx.strokeText(rt, rx, ry);
      ctx.fillStyle = 'rgba(246,214,140,0.96)';
      ctx.fillText(rt, rx, ry);
    } else {
      if (sw < 24 || sh < 22) {
        ctx.restore();
        return;
      }
      var narrowS = sw < 105;
      ctx.font = '600 ' + (narrowS ? 9 : 11) + 'px Candara, "Segoe UI", sans-serif';
      var txt = String(z.index);
      if (sw >= 105) {
        var nm = z.name || '';
        if (nm.indexOf('The ') === 0) nm = nm.slice(4);
        var full = z.index + ' \u00b7 ' + nm;
        if (ctx.measureText(full).width <= sw - 16) txt = full;else {
          var cut = full;
          while (cut.length > 3 && ctx.measureText(cut + '\u2026').width > sw - 16) cut = cut.slice(0, cut.length - 1);
          txt = cut + '\u2026';
        }
      }
      var px = x0 + (narrowS ? 5 : 8),
        py = y0 + (narrowS ? 4 : 6);
      ctx.strokeText(txt, px, py);
      ctx.fillStyle = 'rgba(215,210,194,0.95)';
      ctx.fillText(txt, px, py);
    }
    ctx.restore();
  }
  function drawHeaders2D(ctx, W, H) {
    if (state.cur === 'cast') {
      drawHeadersCast2D(ctx, W, H);
      return;
    }
    var c = state.cam2,
      k = c.k;
    ctx.save();
    ctx.fillStyle = 'rgba(7,17,27,0.80)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(228,182,91,0.25)';
    ctx.beginPath();
    ctx.moveTo(0, 46.5);
    ctx.lineTo(W, 46.5);
    ctx.stroke();
    var story = state.cur === 'story';
    ctx.textBaseline = 'top';
    ctx.textAlign = 'left';
    ctx.font = '600 14px Baskerville, Georgia, serif';
    ctx.fillStyle = 'rgba(246,214,140,0.96)';
    var title = story ? 'Story order' : 'Organized by type';
    ctx.fillText(title, 12, 7);
    if (W > 620) {
      var tw = ctx.measureText(title).width;
      ctx.font = '11px Candara, "Segoe UI", sans-serif';
      ctx.fillStyle = 'rgba(163,184,201,0.9)';
      ctx.fillText(story ? STORY.stations.length + ' myth stations in library order, then entries not in any myth' : 'Each type in its own labelled zone, sized by importance', 12 + tw + 14, 11);
    }
    var zones = state.zones || [];
    for (var i = 0; i < zones.length; i++) drawZoneLabel2D(ctx, zones[i], c, k, W, H);
    ctx.restore();
  }
  function paintNode2D(ctx, i, x, y, r, alpha, shapes) {
    var t = ENTRIES[i].type,
      col = TYPE_COLOR[t] || '#fff';
    ctx.globalAlpha = alpha;
    if (shapes) {
      if (t === 'group') drawShape(ctx, t, x, y, r, 'rgba(7,17,27,0.85)', col, 1.8);else drawShape(ctx, t, x, y, r, col, 'rgba(7,17,27,0.9)', 1);
    } else {
      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(x, y, r * 0.82, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  function draw2D() {
    var ctx = ctx2d,
      W = state.W,
      H = state.H,
      c = state.cam2,
      k = c.k,
      dpr = state.dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    if (state.cur === 'cast') {
      // phase bands
      for (var pi = 0; pi < PHASES.length; pi++) {
        var x0 = (pi * PHASE_W - c.x) * k,
          x1 = ((pi + 1) * PHASE_W - c.x) * k;
        if (x1 < 0 || x0 > W) continue;
        ctx.fillStyle = pi % 2 ? 'rgba(22,49,73,0.28)' : 'rgba(10,25,40,0.18)';
        ctx.fillRect(x0, 0, x1 - x0, H);
        ctx.strokeStyle = 'rgba(228,182,91,0.28)';
        ctx.lineWidth = 1;
        ctx.setLineDash([4, 6]);
        ctx.beginPath();
        ctx.moveTo(Math.round(x0) + 0.5, 0);
        ctx.lineTo(Math.round(x0) + 0.5, H);
        ctx.stroke();
        ctx.setLineDash([]);
      }
      // lane stripes
      for (var li = 0; li < TYPE_ORDER.length; li++) {
        var y0 = (TOP + li * LANE_H - c.y) * k,
          y1 = (TOP + (li + 1) * LANE_H - c.y) * k;
        if (y1 < 0 || y0 > H) continue;
        ctx.fillStyle = 'rgba(7,17,27,0.20)';
        ctx.fillRect(0, y0, W, y1 - y0);
        ctx.strokeStyle = 'rgba(126,168,200,0.10)';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(0, Math.round(y0) + 0.5);
        ctx.lineTo(W, Math.round(y0) + 0.5);
        ctx.stroke();
      }
    } else {
      drawPanels2D(ctx, W, H, c, k);
    }
    for (var i = 0; i < N; i++) {
      sxA[i] = (wX[i] - c.x) * k;
      syA[i] = (wY2[i] - c.y) * k;
    }
    // base edges: one path per family; cull edges whose ends are both off screen
    var selKey = state.sel && state.visible.has(state.sel) ? state.sel : null;
    var edgeAlpha = selKey ? 0.07 : clamp(0.11 + k * 0.10, 0.09, 0.34);
    var MARG = 16;
    for (var f = 0; f < FAM_ORDER.length; f++) {
      var fam = FAM_ORDER[f];
      if (!state.fams.has(fam)) continue;
      ctx.beginPath();
      for (var ei = 0; ei < EA.length; ei++) {
        if (ER[ei] !== f) continue;
        var a = EA[ei],
          b = EB[ei];
        if (!state.visArr[a] || !state.visArr[b]) continue;
        var xa = sxA[a],
          ya = syA[a],
          xb = sxA[b],
          yb = syA[b];
        if (xa < -MARG && xb < -MARG || xa > W + MARG && xb > W + MARG || ya < -MARG && yb < -MARG || ya > H + MARG && yb > H + MARG) continue;
        ctx.moveTo(xa, ya);
        ctx.lineTo(xb, yb);
      }
      ctx.globalAlpha = edgeAlpha;
      ctx.strokeStyle = FAM_COLOR[fam];
      ctx.lineWidth = 1;
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
    // nodes
    var shapes = k >= 0.72,
      sF = radiusScale2D(k),
      margin = 24;
    var selI = -1;
    var nbSet = null;
    if (selKey) {
      selI = IDX.get(selKey);
      nbSet = new Set();
      var _iterator5 = _createForOfIteratorHelper(neighborIdx(selKey)),
        _step5;
      try {
        for (_iterator5.s(); !(_step5 = _iterator5.n()).done;) {
          var _step5$value = _slicedToArray(_step5.value, 1),
            _i2 = _step5$value[0];
          if (state.visArr[_i2]) nbSet.add(_i2);
        }
      } catch (err) {
        _iterator5.e(err);
      } finally {
        _iterator5.f();
      }
    }
    if (selKey) {
      if (!shapes) {
        // dim nodes as circles, batched by type
        for (var _t4 = 0; _t4 < TYPE_ORDER.length; _t4++) {
          ctx.beginPath();
          var any = false;
          for (var _i3 = 0; _i3 < N; _i3++) {
            if (state.visArr[_i3] !== 1 || typeA[_i3] !== _t4 || _i3 === selI || nbSet.has(_i3)) continue;
            var x = sxA[_i3],
              y = syA[_i3];
            if (x < -margin || x > W + margin || y < -margin || y > H + margin) continue;
            ctx.moveTo(x + rad[_i3] * sF, y);
            ctx.arc(x, y, rad[_i3] * sF * 0.82, 0, Math.PI * 2);
            any = true;
          }
          if (any) {
            ctx.globalAlpha = 0.18;
            ctx.fillStyle = TYPE_COLOR[TYPE_ORDER[_t4]];
            ctx.fill();
          }
        }
      } else {
        for (var _i4 = 0; _i4 < N; _i4++) {
          if (state.visArr[_i4] !== 1 || _i4 === selI || nbSet.has(_i4)) continue;
          var _x = sxA[_i4],
            _y = syA[_i4];
          if (_x < -margin || _x > W + margin || _y < -margin || _y > H + margin) continue;
          paintNode2D(ctx, _i4, _x, _y, rad[_i4] * sF, 0.18, true);
        }
      }
      for (var _i5 = 0; _i5 < N; _i5++) {
        if (state.visArr[_i5] !== 1) continue;
        if (_i5 !== selI && !nbSet.has(_i5)) continue;
        var _x2 = sxA[_i5],
          _y2 = syA[_i5];
        if (_x2 < -margin || _x2 > W + margin || _y2 < -margin || _y2 > H + margin) continue;
        paintNode2D(ctx, _i5, _x2, _y2, rad[_i5] * sF, 1, shapes);
      }
    } else if (!shapes) {
      for (var _t5 = 0; _t5 < TYPE_ORDER.length; _t5++) {
        ctx.beginPath();
        var _any = false;
        for (var _i6 = 0; _i6 < N; _i6++) {
          if (state.visArr[_i6] !== 1 || typeA[_i6] !== _t5) continue;
          var _x3 = sxA[_i6],
            _y3 = syA[_i6];
          if (_x3 < -margin || _x3 > W + margin || _y3 < -margin || _y3 > H + margin) continue;
          ctx.moveTo(_x3 + rad[_i6] * sF, _y3);
          ctx.arc(_x3, _y3, rad[_i6] * sF * 0.82, 0, Math.PI * 2);
          _any = true;
        }
        if (_any) {
          ctx.globalAlpha = 1;
          ctx.fillStyle = TYPE_COLOR[TYPE_ORDER[_t5]];
          ctx.fill();
        }
      }
    } else {
      for (var _i7 = 0; _i7 < N; _i7++) {
        if (state.visArr[_i7] !== 1) continue;
        var _x4 = sxA[_i7],
          _y4 = syA[_i7];
        if (_x4 < -margin || _x4 > W + margin || _y4 < -margin || _y4 > H + margin) continue;
        paintNode2D(ctx, _i7, _x4, _y4, rad[_i7] * sF, 1, true);
      }
    }
    // faint rings on pinned nodes that a filter hides
    var _iterator6 = _createForOfIteratorHelper(trail.pins),
      _step6;
    try {
      for (_iterator6.s(); !(_step6 = _iterator6.n()).done;) {
        var key = _step6.value;
        var _i8 = IDX.get(key);
        if (_i8 === undefined || state.visArr[_i8] === 1) continue;
        var _x5 = sxA[_i8],
          _y5 = syA[_i8];
        if (_x5 < -margin || _x5 > W + margin || _y5 < -margin || _y5 > H + margin) continue;
        ctx.globalAlpha = 0.55;
        paintNode2D(ctx, _i8, _x5, _y5, rad[_i8] * sF, 0.55, true);
      }
    } catch (err) {
      _iterator6.e(err);
    } finally {
      _iterator6.f();
    }
    ctx.globalAlpha = 1;
    drawHeaders2D(ctx, W, H);
    var view2d = {
      x: function x(i) {
        return sxA[i];
      },
      y: function y(i) {
        return syA[i];
      },
      r: function r(i) {
        return rad[i] * sF + (i === state.hoverI ? 1.5 : 0);
      },
      on: function on() {
        return true;
      }
    };
    drawOverlay(ctx, view2d, W, H);
    var getPos = function getPos(i) {
      return {
        x: sxA[i],
        y: syA[i],
        r: rad[i] * sF,
        on: true
      };
    };
    state.labels = drawLabels(ctx, getPos, zoomRatio2D(), 46, W, H);
  }

  /* ---- overlay drawn on top of both views: hot links, trail, pins, rings ---- */
  function drawOverlay(ctx, v, W, H) {
    var selKey = state.sel && state.visible.has(state.sel) ? state.sel : null;
    if (selKey) {
      var si = IDX.get(selKey);
      if (si !== undefined && v.on(si)) {
        var x0 = v.x(si),
          y0 = v.y(si);
        var _iterator7 = _createForOfIteratorHelper(neighborIdx(selKey)),
          _step7;
        try {
          for (_iterator7.s(); !(_step7 = _iterator7.n()).done;) {
            var _step7$value = _slicedToArray(_step7.value, 2),
              i = _step7$value[0],
              n = _step7$value[1];
            if (!state.visArr[i] || !v.on(i)) continue;
            var info = RELS[n.rel] || {
              family: 'other'
            };
            ctx.globalAlpha = 0.85;
            ctx.strokeStyle = FAM_COLOR[info.family] || FAM_COLOR.other;
            ctx.lineWidth = 1.8;
            ctx.beginPath();
            ctx.moveTo(x0, y0);
            ctx.lineTo(v.x(i), v.y(i));
            ctx.stroke();
          }
        } catch (err) {
          _iterator7.e(err);
        } finally {
          _iterator7.f();
        }
      }
    }
    // pinned pairs that share a link: gold highlight (kept even when a filter hides them)
    if (trailEdges.length) {
      ctx.lineCap = 'round';
      var _iterator8 = _createForOfIteratorHelper(trailEdges),
        _step8;
      try {
        for (_iterator8.s(); !(_step8 = _iterator8.n()).done;) {
          var _step8$value = _slicedToArray(_step8.value, 2),
            a = _step8$value[0],
            b = _step8$value[1];
          var ia = IDX.get(a),
            ib = IDX.get(b);
          if (ia === undefined || ib === undefined) continue;
          if (!v.on(ia) || !v.on(ib)) continue;
          var xa = v.x(ia),
            ya = v.y(ia),
            xb = v.x(ib),
            yb = v.y(ib);
          ctx.globalAlpha = 0.55;
          ctx.strokeStyle = 'rgba(7,17,27,0.92)';
          ctx.lineWidth = 7;
          ctx.beginPath();
          ctx.moveTo(xa, ya);
          ctx.lineTo(xb, yb);
          ctx.stroke();
          ctx.globalAlpha = 0.96;
          ctx.strokeStyle = '#f6d68c';
          ctx.lineWidth = 3;
          ctx.beginPath();
          ctx.moveTo(xa, ya);
          ctx.lineTo(xb, yb);
          ctx.stroke();
        }
      } catch (err) {
        _iterator8.e(err);
      } finally {
        _iterator8.f();
      }
      ctx.lineCap = 'butt';
    }
    // pin-order string (dashed terracotta)
    if (trail.pins.length > 1) {
      ctx.setLineDash([8, 6]);
      ctx.strokeStyle = '#f0956f';
      ctx.lineWidth = 2;
      ctx.globalAlpha = 0.9;
      ctx.beginPath();
      var started = false;
      var _iterator9 = _createForOfIteratorHelper(trail.pins),
        _step9;
      try {
        for (_iterator9.s(); !(_step9 = _iterator9.n()).done;) {
          var key = _step9.value;
          var _i9 = IDX.get(key);
          if (_i9 === undefined || !v.on(_i9)) {
            started = false;
            continue;
          }
          var x = v.x(_i9),
            y = v.y(_i9);
          if (!started) {
            ctx.moveTo(x, y);
            started = true;
          } else ctx.lineTo(x, y);
        }
      } catch (err) {
        _iterator9.e(err);
      } finally {
        _iterator9.f();
      }
      ctx.stroke();
      ctx.setLineDash([]);
    }
    // selection and hover rings
    if (selKey) {
      var _si = IDX.get(selKey);
      if (_si !== undefined && v.on(_si)) {
        ctx.globalAlpha = 1;
        ctx.strokeStyle = '#f6d68c';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.arc(v.x(_si), v.y(_si), v.r(_si) + 6, 0, Math.PI * 2);
        ctx.stroke();
      }
    }
    if (state.hover) {
      var hi = IDX.get(state.hover);
      if (hi !== undefined && v.on(hi)) {
        ctx.globalAlpha = 1;
        ctx.strokeStyle = '#f4ecdc';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.arc(v.x(hi), v.y(hi), v.r(hi) + 4.8, 0, Math.PI * 2);
        ctx.stroke();
      }
    }
    // pin markers with their order number
    for (var p = 0; p < trail.pins.length; p++) {
      var _key = trail.pins[p],
        _i0 = IDX.get(_key);
      if (_i0 === undefined || !v.on(_i0)) continue;
      var _x6 = v.x(_i0),
        _y6 = v.y(_i0),
        r = v.r(_i0);
      ctx.globalAlpha = 0.95;
      ctx.strokeStyle = '#f6d68c';
      ctx.lineWidth = 2.6;
      ctx.beginPath();
      ctx.arc(_x6, _y6, r + 6.5, 0, Math.PI * 2);
      ctx.stroke();
      if (state.visArr[_i0] !== 1) {
        ctx.setLineDash([3, 3]);
        ctx.strokeStyle = '#f0c05a';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.arc(_x6, _y6, r + 10.5, 0, Math.PI * 2);
        ctx.stroke();
        ctx.setLineDash([]);
      }
      var bx = _x6 - r - 6,
        by = _y6 - r - 8;
      ctx.globalAlpha = 1;
      ctx.fillStyle = '#f6d68c';
      ctx.beginPath();
      ctx.arc(bx, by, 8.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = '#1d1405';
      ctx.font = '700 10.5px Candara, "Segoe UI", sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(String(p + 1), bx, by + 0.5);
    }
    ctx.globalAlpha = 1;
  }

  /* ---- 3D view: WebGL points and lines with a 2D overlay for labels, pins and the trail ---- */
  var FOV_T = Math.tan(22.5 * Math.PI / 180),
    NEAR = 5;
  var glCanvas = $('gl'),
    ovCanvas = $('glOverlay'),
    ovCtx = ovCanvas.getContext('2d');
  var DEG = function DEG(g) {
    return g * Math.PI / 180;
  };
  var gTmp = {
    x: 0,
    y: 0,
    vz: 0
  };
  var basis = {
    px: 0,
    py: 0,
    pz: 0,
    rx: 1,
    ry: 0,
    rz: 0,
    ux: 0,
    uy: 1,
    uz: 0,
    fx: 0,
    fy: 0,
    fz: -1,
    tanH: 0.6
  };
  var gl = null,
    glNodeProg = null,
    glEdgeProg = null,
    glNodeLoc = null,
    glEdgeLoc = null,
    glNodeVBO = null,
    glEdgeVBO = null;
  var nodeCount = 0,
    edgeCount = 0,
    glMaxPoint = 64;
  function fitDist3D() {
    var aspect = Math.max(0.3, state.W / state.H),
      tanH = FOV_T * aspect;
    var dW = (state.LW / 2 + 90) / tanH;
    var dH = (state.LD / 2 * Math.sin(PITCH3D) + (state.LH3 / 2 + 50) * Math.cos(PITCH3D) + 60) / FOV_T;
    return Math.max(dW, dH) * 1.06;
  }
  function zoomRatio3D() {
    return fitDist3D() / state.cam3.dist;
  }
  function updateBasis() {
    var c = state.cam3,
      tanH = FOV_T * Math.max(0.3, state.W / state.H);
    var cy = Math.cos(c.yaw),
      sy = Math.sin(c.yaw),
      cp = Math.cos(c.pitch),
      sp = Math.sin(c.pitch);
    var ox = sy * cp,
      oy = sp,
      oz = cy * cp;
    var px = c.tx + c.dist * ox,
      py = c.ty + c.dist * oy,
      pz = c.tz + c.dist * oz;
    var fx = -ox,
      fy = -oy,
      fz = -oz;
    var rx = -fz,
      rz = fx;
    var rl = Math.hypot(rx, rz) || 1;
    rx /= rl;
    rz /= rl;
    var ux = -rz * fy,
      uy = rz * fx - rx * fz,
      uz = rx * fy;
    basis = {
      px: px,
      py: py,
      pz: pz,
      rx: rx,
      ry: 0,
      rz: rz,
      ux: ux,
      uy: uy,
      uz: uz,
      fx: fx,
      fy: fy,
      fz: fz,
      tanH: tanH
    };
  }
  function projectAll3D() {
    updateBasis();
    var b = basis,
      W = state.W,
      H = state.H,
      ref = fitDist3D();
    var hw = W / 2,
      hh = H / 2;
    for (var i = 0; i < N; i++) {
      var dx = wX[i] - b.px,
        dy = wY3[i] - b.py,
        dz = wZ3[i] - b.pz;
      var vx = dx * b.rx + dy * b.ry + dz * b.rz;
      var vy = dx * b.ux + dy * b.uy + dz * b.uz;
      var vz = dx * b.fx + dy * b.fy + dz * b.fz;
      if (vz < NEAR) {
        projZ[i] = -1;
        projX[i] = -1e5;
        projY[i] = -1e5;
        projR[i] = 0;
        continue;
      }
      projZ[i] = vz;
      projX[i] = hw + vx / (vz * b.tanH) * hw;
      projY[i] = hh - vy / (vz * FOV_T) * hh;
      projR[i] = clamp(rad[i] * 0.95 * ref / vz, 1.4, 46);
    }
  }
  function hit3D(x, y) {
    var best = null,
      bd = Infinity,
      bz = Infinity,
      bestR = 0;
    for (var i = 0; i < N; i++) {
      if (projZ[i] < NEAR) continue;
      var key = ENTRIES[i].key,
        on = state.visArr[i] === 1;
      if (!on && !pinNo.has(key)) continue;
      var dx = projX[i] - x,
        dy = projY[i] - y,
        reach = Math.max(16, projR[i] + 6);
      var d = dx * dx + dy * dy;
      if (d > reach * reach) continue;
      // the node centre closest to the pointer wins; if two centres nearly coincide (within 1.5 px),
      // the larger node wins, and if the sizes match, the one nearer the camera wins
      var better = d < bd - 2.25;
      if (!better && Math.abs(d - bd) <= 2.25) {
        if (projR[i] > bestR + 0.5) better = true;
        else if (Math.abs(projR[i] - bestR) <= 0.5 && projZ[i] < bz) better = true;
      }
      if (better) {
        bd = Math.min(bd, d);
        bz = projZ[i];
        bestR = projR[i];
        best = key;
      }
    }
    return best;
  }
  var VS_NODE = ['attribute vec3 aPos; attribute vec4 aColor; attribute vec3 aMeta;', 'uniform vec3 uCamPos; uniform vec3 uRight; uniform vec3 uUp; uniform vec3 uFwd;', 'uniform vec2 uTan; uniform vec4 uRef;', 'varying vec4 vColor; varying float vType; varying float vAA;', 'void main(){', '  vec3 d = aPos - uCamPos;', '  float vx = dot(d, uRight), vy = dot(d, uUp), vz = dot(d, uFwd);', '  if (vz < 5.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; vColor = vec4(0.0); vType = 0.0; vAA = 1.0; return; }', '  float pz = (clamp((vz - 500.0) / 30000.0, -1.0, 1.0) * 2.0 - 1.0) * vz;', '  gl_Position = vec4(vx / uTan.x, vy / uTan.y, pz, vz);', '  float px = aMeta.x * (uRef.x / vz) * uRef.y;', '  gl_PointSize = clamp(px, 1.8, uRef.w);', '  vColor = aColor; vType = aMeta.y; vAA = 1.7 / max(gl_PointSize, 1.0);', '}'].join('\n');
  var FS_NODE = ['precision mediump float;', 'varying vec4 vColor; varying float vType; varying float vAA;', 'float sdTri(vec2 p, vec2 p0, vec2 p1, vec2 p2){', '  vec2 e0 = p1 - p0, e1 = p2 - p1, e2 = p0 - p2; vec2 v0 = p - p0, v1 = p - p1, v2 = p - p2;', '  vec2 q0 = v0 - e0 * clamp(dot(v0, e0) / dot(e0, e0), 0.0, 1.0);', '  vec2 q1 = v1 - e1 * clamp(dot(v1, e1) / dot(e1, e1), 0.0, 1.0);', '  vec2 q2 = v2 - e2 * clamp(dot(v2, e2) / dot(e2, e2), 0.0, 1.0);', '  float s = sign(e0.x * e2.y - e0.y * e2.x);', '  vec2 d = min(min(vec2(dot(q0, q0), s * (v0.x * e0.y - v0.y * e0.x)), vec2(dot(q1, q1), s * (v1.x * e1.y - v1.y * e1.x))), vec2(dot(q2, q2), s * (v2.x * e2.y - v2.y * e2.x)));', '  return -sqrt(d.x) * sign(d.y);', '}', 'void main(){', '  vec2 q = gl_PointCoord * 2.0 - 1.0;', '  float d;', '  if (vType < 0.5) { d = (abs(q.x) + abs(q.y) - 0.95) * 0.7071; }', '  else if (vType < 1.5) { d = length(q) - 0.93; }', '  else if (vType < 2.5) { d = sdTri(q, vec2(0.0, 0.95), vec2(0.93, -0.82), vec2(-0.93, -0.82)); }', '  else if (vType < 3.5) { vec2 a = abs(q); d = max(a.x, a.y) - 0.82; }', '  else if (vType < 4.5) { d = max(abs(q.x) * 0.866025 + abs(q.y) * 0.5, abs(q.y)) - 0.86; }', '  else { d = abs(length(q) - 0.74) - 0.20; }', '  float a = 1.0 - smoothstep(-vAA, vAA, d);', '  if (a * vColor.a < 0.012) discard;', '  gl_FragColor = vec4(vColor.rgb, vColor.a * a);', '}'].join('\n');
  var VS_EDGE = ['attribute vec3 aPos; attribute vec4 aColor;', 'uniform vec3 uCamPos; uniform vec3 uRight; uniform vec3 uUp; uniform vec3 uFwd; uniform vec2 uTan;', 'varying vec4 vColor;', 'void main(){', '  vec3 d = aPos - uCamPos;', '  float vx = dot(d, uRight), vy = dot(d, uUp), vz = dot(d, uFwd);', '  if (vz < 5.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); vColor = vec4(0.0); return; }', '  float pz = (clamp((vz - 500.0) / 30000.0, -1.0, 1.0) * 2.0 - 1.0) * vz;', '  gl_Position = vec4(vx / uTan.x, vy / uTan.y, pz, vz);', '  vColor = aColor;', '}'].join('\n');
  var FS_EDGE = 'precision mediump float; varying vec4 vColor; uniform float uMul; void main(){ gl_FragColor = vec4(vColor.rgb, vColor.a * uMul); }';
  function glShader(type, src) {
    var sh = gl.createShader(type);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error('shader: ' + gl.getShaderInfoLog(sh));
    return sh;
  }
  function glProgram(vs, fs) {
    var p = gl.createProgram();
    gl.attachShader(p, glShader(gl.VERTEX_SHADER, vs));
    gl.attachShader(p, glShader(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('link: ' + gl.getProgramInfoLog(p));
    return p;
  }
  function initGL() {
    if (state.glOK) return true;
    if (gl) {
      try {
        gl.getExtension('WEBGL_lose_context');
      } catch (e) {}
    }
    try {
      gl = glCanvas.getContext('webgl', {
        antialias: true,
        alpha: true,
        premultipliedAlpha: false,
        depth: true,
        powerPreference: 'default'
      }) || glCanvas.getContext('experimental-webgl');
      if (!gl) return false;
      glNodeProg = glProgram(VS_NODE, FS_NODE);
      glEdgeProg = glProgram(VS_EDGE, FS_EDGE);
      var nl = function nl(n) {
          return gl.getAttribLocation(glNodeProg, n);
        },
        el = function el(n) {
          return gl.getAttribLocation(glEdgeProg, n);
        },
        nu = function nu(n) {
          return gl.getUniformLocation(glNodeProg, n);
        },
        eu = function eu(n) {
          return gl.getUniformLocation(glEdgeProg, n);
        };
      glNodeLoc = {
        pos: nl('aPos'),
        col: nl('aColor'),
        meta: nl('aMeta'),
        cam: nu('uCamPos'),
        right: nu('uRight'),
        up: nu('uUp'),
        fwd: nu('uFwd'),
        tan: nu('uTan'),
        ref: nu('uRef')
      };
      glEdgeLoc = {
        pos: el('aPos'),
        col: el('aColor'),
        cam: eu('uCamPos'),
        right: eu('uRight'),
        up: eu('uUp'),
        fwd: eu('uFwd'),
        tan: eu('uTan'),
        mul: eu('uMul')
      };
      glNodeVBO = gl.createBuffer();
      glEdgeVBO = gl.createBuffer();
      var rng = gl.getParameter(gl.ALIASED_POINT_SIZE_RANGE);
      glMaxPoint = Math.min(110, rng && rng[1] ? rng[1] : 64);
      glCanvas.addEventListener('webglcontextlost', function (ev) {
        ev.preventDefault();
        state.glOK = false;
        _setMode('2d', true);
      });
      state.glOK = true;
      state.glNodesDirty = true;
      state.glEdgesDirty = true;
      return true;
    } catch (e) {
      state.glOK = false;
      gl = null;
      return false;
    }
  }
  function updateGLNodes() {
    var selKey = state.sel && state.visible.has(state.sel) ? state.sel : null;
    var nbSet = null,
      selI = -1;
    if (selKey) {
      selI = IDX.get(selKey);
      nbSet = new Set();
      var _iterator0 = _createForOfIteratorHelper(neighborIdx(selKey)),
        _step0;
      try {
        for (_iterator0.s(); !(_step0 = _iterator0.n()).done;) {
          var _step0$value = _slicedToArray(_step0.value, 1),
            i = _step0$value[0];
          nbSet.add(i);
        }
      } catch (err) {
        _iterator0.e(err);
      } finally {
        _iterator0.f();
      }
    }
    var out = [];
    for (var _i1 = 0; _i1 < N; _i1++) {
      if (state.visArr[_i1] !== 1) continue;
      var a = selKey ? _i1 === selI || nbSet.has(_i1) ? 1 : 0.16 : 1;
      var c = TYPE_RGB[ENTRIES[_i1].type] || [1, 1, 1];
      out.push(wX[_i1], wY3[_i1], wZ3[_i1], c[0], c[1], c[2], a, 2 * rad[_i1], typeA[_i1], 0);
    }
    var arr = new Float32Array(out);
    gl.bindBuffer(gl.ARRAY_BUFFER, glNodeVBO);
    gl.bufferData(gl.ARRAY_BUFFER, arr, gl.DYNAMIC_DRAW);
    nodeCount = arr.length / 10;
    state.glNodesDirty = false;
  }
  function updateGLEdges() {
    var out = [];
    for (var ei = 0; ei < EA.length; ei++) {
      var a = EA[ei],
        b = EB[ei];
      if (!state.visArr[a] || !state.visArr[b]) continue;
      var fam = FAM_ORDER[ER[ei]];
      if (!state.fams.has(fam)) continue;
      var c = FAM_RGB[fam] || FAM_RGB.other;
      out.push(wX[a], wY3[a], wZ3[a], c[0], c[1], c[2], 0.42, wX[b], wY3[b], wZ3[b], c[0], c[1], c[2], 0.42);
    }
    var arr = new Float32Array(out);
    gl.bindBuffer(gl.ARRAY_BUFFER, glEdgeVBO);
    gl.bufferData(gl.ARRAY_BUFFER, arr, gl.DYNAMIC_DRAW);
    edgeCount = arr.length / 14;
    state.glEdgesDirty = false;
  }
  function setBasisUniforms(loc) {
    var b = basis;
    gl.uniform3f(loc.cam, b.px, b.py, b.pz);
    gl.uniform3f(loc.right, b.rx, b.ry, b.rz);
    gl.uniform3f(loc.up, b.ux, b.uy, b.uz);
    gl.uniform3f(loc.fwd, b.fx, b.fy, b.fz);
    gl.uniform2f(loc.tan, b.tanH, FOV_T);
  }
  function draw3DGL() {
    updateBasis();
    if (state.glNodesDirty) updateGLNodes();
    if (state.glEdgesDirty) updateGLEdges();
    gl.viewport(0, 0, glCanvas.width, glCanvas.height);
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.enable(gl.DEPTH_TEST);
    gl.depthFunc(gl.LEQUAL);
    var selKey = state.sel && state.visible.has(state.sel);
    // edges first, without depth writes
    if (edgeCount) {
      gl.useProgram(glEdgeProg);
      gl.uniform1f(glEdgeLoc.mul, selKey ? 0.4 : 1.0);
      setBasisUniforms(glEdgeLoc);
      gl.bindBuffer(gl.ARRAY_BUFFER, glEdgeVBO);
      gl.enableVertexAttribArray(glEdgeLoc.pos);
      gl.vertexAttribPointer(glEdgeLoc.pos, 3, gl.FLOAT, false, 28, 0);
      gl.enableVertexAttribArray(glEdgeLoc.col);
      gl.vertexAttribPointer(glEdgeLoc.col, 4, gl.FLOAT, false, 28, 12);
      gl.depthMask(false);
      gl.drawArrays(gl.LINES, 0, edgeCount);
      gl.depthMask(true);
      gl.disableVertexAttribArray(glEdgeLoc.pos);
      gl.disableVertexAttribArray(glEdgeLoc.col);
    }
    if (nodeCount) {
      gl.useProgram(glNodeProg);
      setBasisUniforms(glNodeLoc);
      gl.uniform4f(glNodeLoc.ref, fitDist3D(), 0.95 * state.dpr, 0, glMaxPoint);
      gl.bindBuffer(gl.ARRAY_BUFFER, glNodeVBO);
      gl.enableVertexAttribArray(glNodeLoc.pos);
      gl.vertexAttribPointer(glNodeLoc.pos, 3, gl.FLOAT, false, 40, 0);
      gl.enableVertexAttribArray(glNodeLoc.col);
      gl.vertexAttribPointer(glNodeLoc.col, 4, gl.FLOAT, false, 40, 12);
      gl.enableVertexAttribArray(glNodeLoc.meta);
      gl.vertexAttribPointer(glNodeLoc.meta, 3, gl.FLOAT, false, 40, 28);
      gl.drawArrays(gl.POINTS, 0, nodeCount);
      gl.disableVertexAttribArray(glNodeLoc.pos);
      gl.disableVertexAttribArray(glNodeLoc.col);
      gl.disableVertexAttribArray(glNodeLoc.meta);
    }
  }
  function projectOne(x, y, z) {
    var b = basis,
      dx = x - b.px,
      dy = y - b.py,
      dz = z - b.pz;
    gTmp.vz = dx * b.fx + dy * b.fy + dz * b.fz;
    if (gTmp.vz < NEAR) return false;
    gTmp.x = state.W / 2 + (dx * b.rx + dy * b.ry + dz * b.rz) / (gTmp.vz * b.tanH) * (state.W / 2);
    gTmp.y = state.H / 2 - (dx * b.ux + dy * b.uy + dz * b.uz) / (gTmp.vz * FOV_T) * (state.H / 2);
    return true;
  }
  function hexRGB(hex) {
    var h = String(hex || '#ffffff').replace('#', '');
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    var n = parseInt(h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  function shadeRGB(rgb, f) {
    return 'rgb(' + Math.round(clamp(rgb[0] * f, 0, 255)) + ',' + Math.round(clamp(rgb[1] * f, 0, 255)) + ',' + Math.round(clamp(rgb[2] * f, 0, 255)) + ')';
  }
  /* A tinted box (top, front, back and side faces) seen from the 3D camera. */
  function drawBox3D(ctx, z, alpha, W, H) {
    var colHex = z.kind === 'type' ? TYPE_COLOR[z.type] || '#ffffff' : z.kind === 'rest' ? '#e4b65b' : (z.row || 0) % 2 === 0 ? '#3d78a8' : '#2a567c';
    var rgb = hexRGB(colHex);
    var x0 = z.x0,
      x1 = z.x1,
      y0 = z.y0,
      y1 = z.y1,
      z0 = z.z0,
      z1 = z.z1;
    var faces = [
      { n: [0, 0, -1], pts: [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]], s: 0.55 },
      { n: [-1, 0, 0], pts: [[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]], s: 0.60 },
      { n: [1, 0, 0], pts: [[x1, y0, z0], [x1, y0, z1], [x1, y1, z1], [x1, y1, z0]], s: 0.60 },
      { n: [0, 0, 1], pts: [[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], s: 0.74 },
      { n: [0, 1, 0], pts: [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], s: 1.0 }
    ];
    for (var fi = 0; fi < faces.length; fi++) {
      var f = faces[fi];
      var cx = (f.pts[0][0] + f.pts[2][0]) / 2,
        cy = (f.pts[0][1] + f.pts[2][1]) / 2,
        cz = (f.pts[0][2] + f.pts[2][2]) / 2;
      if ((basis.px - cx) * f.n[0] + (basis.py - cy) * f.n[1] + (basis.pz - cz) * f.n[2] <= 0) continue;
      var ok = true,
        px = [],
        py = [];
      for (var pi = 0; pi < 4; pi++) {
        if (!projectOne(f.pts[pi][0], f.pts[pi][1], f.pts[pi][2])) {
          ok = false;
          break;
        }
        px.push(gTmp.x);
        py.push(gTmp.y);
      }
      if (!ok) continue;
      var minx = Math.min(px[0], px[1], px[2], px[3]),
        maxx = Math.max(px[0], px[1], px[2], px[3]);
      var miny = Math.min(py[0], py[1], py[2], py[3]),
        maxy = Math.max(py[0], py[1], py[2], py[3]);
      if (maxx < 0 || minx > W || maxy < 0 || miny > H) continue;
      ctx.beginPath();
      ctx.moveTo(px[0], py[0]);
      ctx.lineTo(px[1], py[1]);
      ctx.lineTo(px[2], py[2]);
      ctx.lineTo(px[3], py[3]);
      ctx.closePath();
      ctx.globalAlpha = alpha * f.s;
      ctx.fillStyle = shadeRGB(rgb, 0.5 + 0.5 * f.s);
      ctx.fill();
      ctx.globalAlpha = Math.min(0.85, alpha * 2.2);
      ctx.strokeStyle = shadeRGB(rgb, 0.95);
      ctx.lineWidth = 1;
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }
  function drawPanels3D(ctx, W, H) {
    if (state.cur === 'cast') return;
    var zs = state.zones3 || [];
    if (!zs.length) return;
    var order = zs.slice().sort(function (a, b) {
      return a.z0 - b.z0;
    });
    for (var i = 0; i < order.length; i++) {
      var z = order[i];
      drawBox3D(ctx, z, z.kind === 'station' ? 0.30 : 0.24, W, H);
    }
    for (var j = 0; j < zs.length; j++) {
      var zl = zs[j];
      if (!projectOne(zl.x0, zl.y1, zl.z1)) continue;
      var ax = gTmp.x,
        ay = gTmp.y;
      if (!projectOne(zl.x1, zl.y1, zl.z1)) continue;
      var cellW = Math.abs(gTmp.x - ax);
      if (zl.kind === 'station' && cellW < 85) continue;
      if (zl.kind === 'type' && cellW < 55) continue;
      var lx = Math.max(10, Math.min(W - 230, ax + 6)),
        ly = Math.max(50, Math.min(H - 22, ay - 20));
      var txt;
      if (zl.kind === 'type') txt = (cellW < 150 && zl.short ? zl.short : zl.name) + '  \u00b7  ' + zl.count;else if (zl.kind === 'rest') txt = 'NOT IN ANY MYTH  \u00b7  ' + zl.count + ' entries';else {
        var nm = zl.name || '';
        if (nm.indexOf('The ') === 0) nm = nm.slice(4);
        txt = zl.index + ' \u00b7 ' + nm;
        while (txt.length > 4 && ctx.measureText(txt).width > Math.max(60, cellW - 14)) txt = txt.slice(0, txt.length - 1);
      }
      ctx.save();
      ctx.font = zl.kind === 'station' ? '600 11px Candara, "Segoe UI", sans-serif' : '700 12px Candara, "Segoe UI", sans-serif';
      ctx.textAlign = 'left';
      ctx.textBaseline = 'top';
      ctx.lineWidth = 3;
      ctx.strokeStyle = 'rgba(7,17,27,0.92)';
      ctx.strokeText(txt, lx, ly);
      ctx.fillStyle = zl.kind === 'type' ? TYPE_COLOR[zl.type] || '#f4ecdc' : zl.kind === 'rest' ? 'rgba(246,214,140,0.96)' : 'rgba(215,210,194,0.95)';
      ctx.fillText(txt, lx, ly);
      ctx.restore();
    }
  }
  function drawOverlay3D() {
    var ctx = ovCtx,
      W = state.W,
      H = state.H,
      dpr = state.dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    updateBasis();
    drawPanels3D(ctx, W, H);
    // top strip with phase names placed at the projected centre of each phase band
    ctx.save();
    ctx.fillStyle = 'rgba(7,17,27,0.80)';
    ctx.fillRect(0, 0, W, 46);
    ctx.strokeStyle = 'rgba(228,182,91,0.25)';
    ctx.beginPath();
    ctx.moveTo(0, 46.5);
    ctx.lineTo(W, 46.5);
    ctx.stroke();
    ctx.textBaseline = 'top';
    ctx.textAlign = 'left';
    if (state.cur === 'cast') {
    var zFront = -((TYPE_ORDER.length - 1) / 2) * LANE3D_DEPTH - 70;
    for (var pi = 0; pi < PHASES.length; pi++) {
      var ph = PHASES[pi];
      var okL = projectOne(pi * PHASE_W + 10, 0, zFront),
        lx = okL ? gTmp.x : -1;
      var okR = projectOne((pi + 1) * PHASE_W - 10, 0, zFront),
        rx = okR ? gTmp.x : W + 1;
      var vx0 = Math.max(lx, 0),
        vx1 = Math.min(rx, W),
        vw = vx1 - vx0;
      if (vw < 70 || vx1 <= 0 || vx0 >= W) continue;
      var narrow = vw < 190,
        tiny = vw < 165,
        pad = tiny ? 4 : narrow ? 5 : 12;
      ctx.save();
      ctx.beginPath();
      ctx.rect(vx0, 0, vw, 46);
      ctx.clip();
      ctx.font = '600 ' + (tiny ? 11 : narrow ? 12 : 14) + 'px Baskerville, Georgia, serif';
      ctx.fillStyle = 'rgba(246,214,140,0.96)';
      ctx.fillText(ph.name, vx0 + pad, narrow ? 9 : 7);
      if (!narrow) {
        ctx.font = '11px Candara, "Segoe UI", sans-serif';
        ctx.fillStyle = 'rgba(163,184,201,0.9)';
        ctx.fillText('Phase ' + (pi + 1) + ' of 6 · ' + ph.era, vx0 + 12, 26);
      }
      ctx.restore();
    }
    } else {
      ctx.font = '600 14px Baskerville, Georgia, serif';
      ctx.fillStyle = 'rgba(246,214,140,0.96)';
      var ttl = state.cur === 'story' ? 'Story order' : 'Organized by type';
      ctx.fillText(ttl, 12, 7);
      if (W > 620) {
        var ttw = ctx.measureText(ttl).width;
        ctx.font = '11px Candara, "Segoe UI", sans-serif';
        ctx.fillStyle = 'rgba(163,184,201,0.9)';
        ctx.fillText(state.cur === 'story' ? STORY.stations.length + ' myth stations in library order, then entries not in any myth' : 'Each type in its own panel, sized by importance', 12 + ttw + 14, 11);
      }
    }
    // lane labels at the left side of the view
    if (state.cur === 'cast') {
    var leftX = state.cam3.tx - state.cam3.dist * basis.tanH * 0.86;
    for (var li = 0; li < TYPE_ORDER.length; li++) {
      var _t6 = TYPE_ORDER[li],
        z = (li - (TYPE_ORDER.length - 1) / 2) * LANE3D_DEPTH;
      if (!projectOne(leftX, 0, z)) continue;
      var ty = gTmp.y;
      if (ty < 56 || ty > H - 10) continue;
      ctx.font = '600 11px Candara, "Segoe UI", sans-serif';
      var tw = ctx.measureText(LANE_LABEL_SHORT[_t6]).width;
      ctx.globalAlpha = 0.9;
      ctx.fillStyle = 'rgba(7,17,27,0.74)';
      ctx.fillRect(6, ty - 8, tw + 24, 18);
      ctx.globalAlpha = 1;
      ctx.fillStyle = TYPE_COLOR[_t6];
      ctx.beginPath();
      ctx.arc(14, ty + 1, 4, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = 'rgba(222,218,204,0.96)';
      ctx.textBaseline = 'middle';
      ctx.textAlign = 'left';
      ctx.fillText(LANE_LABEL_SHORT[_t6], 23, ty + 1);
    }
    }
    ctx.restore();
    var view3d = {
      x: function x(i) {
        return projX[i];
      },
      y: function y(i) {
        return projY[i];
      },
      r: function r(i) {
        return projR[i];
      },
      on: function on(i) {
        return projZ[i] >= NEAR;
      }
    };
    drawOverlay(ctx, view3d, W, H);
    var getPos = function getPos(i) {
      return {
        x: projX[i],
        y: projY[i],
        r: projR[i],
        on: projZ[i] >= NEAR
      };
    };
    state.labels = drawLabels(ctx, getPos, zoomRatio3D(), 46, W, H);
  }
  function draw3D() {
    if (!state.glOK) return;
    projectAll3D();
    draw3DGL();
    drawOverlay3D();
  }
  function glNodesDirty() {
    state.glNodesDirty = true;
  }
  function reset3D() {
    var c = state.cam3;
    c.yaw = 0;
    c.pitch = PITCH3D;
    c.tx = state.LW / 2;
    c.ty = state.CY;
    c.tz = state.CZ;
    c.dist = fitDist3D();
    updateZoomLabel();
    requestDraw();
  }
  function orbit3D(dYaw, dPitch, dDist) {
    var c = state.cam3;
    if (dYaw) c.yaw += dYaw;
    if (dPitch) c.pitch = clamp(c.pitch + dPitch, 0.04, 1.15);
    if (dDist) c.dist = clamp(c.dist * dDist, fitDist3D() * 0.06, fitDist3D() * 4.5);
    updateZoomLabel();
    requestDraw();
  }
  function zoomAt3D(factor, sx, sy) {
    var c = state.cam3,
      fit = fitDist3D();
    var d2 = clamp(c.dist * factor, fit * 0.06, fit * 4.5);
    updateBasis();
    var b = basis;
    var tanH = b.tanH;
    var kx = (sx - state.W / 2) / (state.W / 2) * tanH;
    var ky = -(sy - state.H / 2) / (state.H / 2) * FOV_T;
    var frac = 1 - d2 / c.dist;
    var amountX = kx * c.dist * frac,
      amountY = ky * c.dist * frac;
    c.tx += b.rx * amountX + b.ux * amountY;
    c.ty += b.ry * amountX + b.uy * amountY;
    c.tz += b.rz * amountX + b.uz * amountY;
    c.dist = d2;
    updateZoomLabel();
    requestDraw();
  }
  function pan3D(dx, dy) {
    var c = state.cam3;
    updateBasis();
    var b = basis;
    var wpp = 2 * c.dist * FOV_T * Math.max(0.3, state.W / state.H) / state.W;
    c.tx += (-b.rx * dx + b.ux * dy) * wpp;
    c.ty += (-b.ry * dx + b.uy * dy) * wpp;
    c.tz += (-b.rz * dx + b.uz * dy) * wpp;
  }
  function center3D(key, zoomRatio) {
    var i = IDX.get(key);
    if (i === undefined) return;
    var c = state.cam3;
    if (zoomRatio) c.dist = clamp(fitDist3D() / zoomRatio, fitDist3D() * 0.06, fitDist3D() * 4.5);
    // keep the camera direction and move the target to the node
    c.tx = wX[i];
    c.ty = wY3[i];
    c.tz = wZ3[i];
    updateZoomLabel();
    requestDraw();
  }

  /* ---- shared UI helpers ---- */
  var detail = $('detail'),
    backdrop = $('backdrop'),
    tip = $('tip');
  var isMobile = function isMobile() {
    return window.matchMedia('(max-width: 880px)').matches;
  };
  function updateZoomLabel() {
    var z = state.mode === '3d' ? zoomRatio3D() : zoomRatio2D();
    var el = $('zoomLevel');
    if (el) el.textContent = Math.round(z * 100) + '%';
  }
  function requestDraw() {
    if (state.needDraw) return;
    state.needDraw = true;
    state.raf = requestAnimationFrame(function () {
      state.needDraw = false;
      var t0 = now();
      if (state.mode === '3d' && state.glOK) draw3D();else draw2D();
      var dt = now() - t0;
      perf.lastDrawMs = +dt.toFixed(2);
      perf.draws++;
      perf.drawMsSum += dt;
    });
  }
  function resizeCanvases() {
    var wrap = $('stageWrap');
    state.W = Math.max(120, wrap.clientWidth);
    state.H = Math.max(120, wrap.clientHeight);
    state.dpr = Math.min(window.devicePixelRatio || 1, 2);
    for (var _i10 = 0, _arr = [canvas2d, glCanvas, ovCanvas]; _i10 < _arr.length; _i10++) {
      var c = _arr[_i10];
      c.width = Math.round(state.W * state.dpr);
      c.height = Math.round(state.H * state.dpr);
    }
    state.glNodesDirty = true;
    state.glEdgesDirty = true;
    requestDraw();
  }
  function focusStage() {
    var sw = $('stageWrap');
    if (sw && sw.scrollIntoView) sw.scrollIntoView({
      block: 'center',
      inline: 'nearest',
      behavior: 'auto'
    });
  }
  function centerOnSelection(zr) {
    if (state.mode === '3d') center3D(state.sel, zr);else center2D(state.sel, fitK2D() * zr);
  }
  function showTip(key, cx, cy) {
    if (!key) {
      tip.hidden = true;
      return;
    }
    var e = BYKEY.get(key);
    if (!e) {
      tip.hidden = true;
      return;
    }
    tip.innerHTML = '<b>' + esc(M.dispName(e)) + '</b><span>' + esc(M.typeName(e.type)) + ' &middot; ' + esc(M.phaseName(e.phase)) + (e.tag ? '<br>' + esc(e.tag) : '') + '</span>';
    tip.hidden = false;
    var tw = tip.offsetWidth,
      th = tip.offsetHeight;
    var tx = cx + 16,
      ty = cy + 16;
    if (tx + tw > window.innerWidth - 8) tx = cx - tw - 12;
    if (ty + th > window.innerHeight - 8) ty = cy - th - 12;
    tip.style.left = Math.max(8, tx) + 'px';
    tip.style.top = Math.max(8, ty) + 'px';
  }
  function _select(key, center) {
    state.sel = key || null;
    if (key) {
      M.renderDetail(detail, key);
      detail.setAttribute('aria-hidden', 'false');
      if (isMobile()) {
        detail.classList.add('open');
        backdrop.hidden = false;
        lastOpenAt = now();
      } else detail.classList.remove('open');
      if (center) centerOnSelection(1.5);
    } else {
      detail.innerHTML = homeHTML;
      M.setDocTitle(null);
      detail.classList.remove('open');
      backdrop.hidden = true;
      if (isMobile()) detail.setAttribute('aria-hidden', 'true');
    }
    state.glNodesDirty = true;
    updateHash();
    requestDraw();
  }
  function closeDrawer() {
    detail.classList.remove('open');
    backdrop.hidden = true;
    if (isMobile()) detail.setAttribute('aria-hidden', 'true');
  }
  M.closeHooks.push(function (container) {
    if (container === detail) _select(null, false);
  });
  // A tap on a node opens the sheet on pointerup; the follow-up click can land on the backdrop.
  // Ignore backdrop clicks for a moment after the sheet opens so the sheet stays open.
  backdrop.addEventListener('click', function () {
    if (now() - lastOpenAt < 450) return;
    closeDrawer();
  });
  M.wireDetail(detail, function (key) {
    if (!state.visible.has(key)) resetFilters(false);
    _select(key, false);
    focusStage();
    centerOnSelection(Math.max(state.mode === '3d' ? zoomRatio3D() : zoomRatio2D(), 1.4));
  });
  function pinLabel(key) {
    return isPinned(key) ? "\u2605 Unpin from trail" : "\u2606 Pin to trail";
  }
  function updatePinButton() {
    var b = detail.querySelector('[data-pin]');
    if (!b) return;
    var k = b.getAttribute('data-pin');
    b.textContent = pinLabel(k);
    b.setAttribute('aria-pressed', isPinned(k) ? 'true' : 'false');
  }
  M.detailHooks.push(function (container, e) {
    if (container !== detail) return;
    var head = container.querySelector('.detail-head');
    if (!head) return;
    var act = document.createElement('div');
    act.className = 'detail-actions';
    act.innerHTML = '<button type="button" class="btn small pinbtn" data-pin="' + esc(e.key) + '" aria-pressed="' + isPinned(e.key) + '">' + pinLabel(e.key) + '</button>' + (e.type === 'myth' && window.MYTHS && window.MYTHS.myths && window.MYTHS.myths[e.key] ? '<a class="btn small primary" href="#m=' + encodeURIComponent(e.key) + '">Read the story &rarr;</a>' : '<a class="btn small" href="#f=' + encodeURIComponent(e.key) + '">Open figure page &rarr;</a>') + '<a class="btn small ghost" href="#timeline=list">Timeline &amp; list &rarr;</a>';
    head.insertAdjacentElement('afterend', act);
  });
  detail.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-pin]');
    if (!b) return;
    pinToggle(b.getAttribute('data-pin'));
  });
  function updateHash() {
    try {
      history.replaceState(null, '', state.sel ? '#e=' + encodeURIComponent(state.sel) : location.pathname + location.search + '#web');
    } catch (e) {}
  }
  function updateStats() {
    var edges = 0;
    for (var ei = 0; ei < EA.length; ei++) {
      if (state.visArr[EA[ei]] && state.visArr[EB[ei]] && state.fams.has(FAM_ORDER[ER[ei]])) edges++;
    }
    $('statVis').innerHTML = 'Showing <b>' + state.visible.size + '</b> of ' + ENTRIES.length + ' entries &middot; <b>' + edges + '</b> of ' + EDGES.length + ' links' + (state.focus ? ' &middot; <b>focused</b> on ' + state.focus.size + ' entries' : '');
  }
  function renderList() {
    var listWrap = $('listWrap'),
      visList = $('visList');
    if (!listWrap || !visList || !listWrap.open) return;
    var list = SORTED.map(function (i) {
      return ENTRIES[i];
    }).filter(function (e) {
      return state.visible.has(e.key);
    });
    var LIMIT = 300;
    visList.innerHTML = list.slice(0, LIMIT).map(function (e) {
      return '<button type="button" class="entry-card" data-key="' + esc(e.key) + '">' + M.shape(e.type) + '<span><b>' + esc(M.dispName(e)) + '</b>' + (e.tag ? '<span class="ec-tag">' + esc(e.tag) + '</span>' : '') + '<span class="ec-note study-note">' + esc(e.desc) + '</span>' + '<span class="ec-meta" style="display:block">' + esc(M.typeName(e.type)) + ' &middot; ' + esc(M.phaseName(e.phase)) + (e.group ? ' &middot; ' + esc(e.group) : '') + ' &middot; importance #' + (e.rank || '?') + '</span></span></button>';
    }).join('');
    $('listNote').textContent = (list.length > LIMIT ? 'Showing the first ' + LIMIT + ' of ' + list.length + ' entries. Use search or filters to narrow the list. ' : list.length + ' entries match the current filters. ') + 'Study notes show or hide with the Study notes button.';
  }

  /* ---- controls ---- */
  var TYPE_PIX = {
    god: 'border-radius:0;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)',
    hero: 'border-radius:50%',
    monster: 'border-radius:0;clip-path:polygon(50% 0,100% 100%,0 100%)',
    place: 'border-radius:2px',
    myth: 'border-radius:0;clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%)',
    group: 'background:transparent!important;border:2.5px solid ' + TYPE_COLOR.group + ';border-radius:50%'
  };
  var famRel = {};
  for (var _i11 = 0, _Object$entries = Object.entries(RELS); _i11 < _Object$entries.length; _i11++) {
    var _Object$entries$_i = _slicedToArray(_Object$entries[_i11], 2),
      rel = _Object$entries$_i[0],
      info = _Object$entries$_i[1];
    (famRel[info.family] = famRel[info.family] || []).push(rel);
  }
  function buildControls() {
    var typeChips = $('typeChips'),
      famChips = $('famChips'),
      phaseSel = $('phaseSel'),
      groupSel = $('groupSel');
    var C = {
      type: {},
      phase: {},
      group: {}
    };
    var _iterator1 = _createForOfIteratorHelper(ENTRIES),
      _step1;
    try {
      for (_iterator1.s(); !(_step1 = _iterator1.n()).done;) {
        var e = _step1.value;
        C.type[e.type] = (C.type[e.type] || 0) + 1;
        C.phase[e.phase] = (C.phase[e.phase] || 0) + 1;
        if (e.group) C.group[e.group] = (C.group[e.group] || 0) + 1;
      }
    } catch (err) {
      _iterator1.e(err);
    } finally {
      _iterator1.f();
    }
    typeChips.innerHTML = TYPE_ORDER.map(function (t) {
      return '<button type="button" class="chip" data-type="' + t + '" aria-pressed="true" title="Toggle ' + esc(M.typeName(t)) + '"><span class="swatch t-' + t + '" style="background:' + TYPE_COLOR[t] + ';' + TYPE_PIX[t] + '"></span>' + esc(M.typeName(t)) + ' <span class="count">' + (C.type[t] || 0) + '</span></button>';
    }).join('');
    typeChips.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-type]');
      if (!b) return;
      var t = b.getAttribute('data-type');
      if (state.types.has(t)) state.types.delete(t);else state.types.add(t);
      b.setAttribute('aria-pressed', state.types.has(t));
      refreshVisible();
    });
    phaseSel.innerHTML = '<option value="all">All phases (' + ENTRIES.length + ')</option>' + PHASES.map(function (p) {
      return '<option value="' + p.key + '">' + esc(p.name) + ' (' + (C.phase[p.key] || 0) + ')</option>';
    }).join('');
    phaseSel.addEventListener('change', function () {
      state.phase = phaseSel.value;
      refreshVisible();
    });
    var gl = Object.keys(C.group).sort(function (a, b) {
      return C.group[b] - C.group[a] || a.localeCompare(b);
    });
    groupSel.innerHTML = '<option value="all">All groups (' + gl.length + ')</option>' + gl.map(function (g) {
      return '<option value="' + esc(g) + '">' + esc(g) + ' (' + C.group[g] + ')</option>';
    }).join('');
    groupSel.addEventListener('change', function () {
      state.group = groupSel.value;
      refreshVisible();
    });
    famChips.innerHTML = FAM_ORDER.filter(function (f) {
      return famRel[f];
    }).map(function (f) {
      var n = 0;
      for (var ei = 0; ei < EA.length; ei++) if (ER[ei] === FAMILY_IDX[f]) n++;
      var title = 'Relations: ' + famRel[f].map(function (r) {
        return RELS[r].out;
      }).join(', ');
      return '<button type="button" class="chip" data-fam="' + f + '" aria-pressed="true" title="' + esc(title) + '"><span class="dot" style="background:' + FAM_COLOR[f] + '"></span>' + esc(FAMILY_NAME[f]) + ' <span class="count">' + n + '</span></button>';
    }).join('');
    famChips.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-fam]');
      if (!b) return;
      var f = b.getAttribute('data-fam');
      if (state.fams.has(f)) state.fams.delete(f);else state.fams.add(f);
      b.setAttribute('aria-pressed', state.fams.has(f));
      state.glEdgesDirty = true;
      refreshVisible();
    });
  }
  function resetFilters(refit) {
    state.types = new Set(TYPE_ORDER);
    state.phase = 'all';
    state.group = 'all';
    state.fams = new Set(FAM_ORDER);
    $('typeChips').querySelectorAll('[data-type]').forEach(function (b) {
      return b.setAttribute('aria-pressed', 'true');
    });
    $('famChips').querySelectorAll('[data-fam]').forEach(function (b) {
      return b.setAttribute('aria-pressed', 'true');
    });
    $('phaseSel').value = 'all';
    $('groupSel').value = 'all';
    state.glEdgesDirty = true;
    refreshVisible();
    if (refit) {
      if (state.mode === '3d') reset3D();else fit2D();
    }
  }
  function resetView() {
    if (state.mode === '3d') reset3D();else fit2D();
  }
  function _setMode(m, force) {
    m = m === '3d' ? '3d' : '2d';
    if (m === '3d' && !initGL()) m = '2d';
    if (state.mode === m && !force) return;
    if (state.mode === '2d' && m === '3d') {
      var c2 = state.cam2,
        zr = zoomRatio2D(),
        fit = fitDist3D();
      state.cam3.tx = c2.x + state.W / (2 * c2.k);
      var wy = c2.y + state.H / (2 * c2.k);
      if (state.cur === 'cast') {
        var laneF = clamp((wy - TOP) / LANE_H, 0, TYPE_ORDER.length - 1);
        state.cam3.tz = (laneF - (TYPE_ORDER.length - 1) / 2) * LANE3D_DEPTH;
      } else {
        state.cam3.tz = state.CZ;
      }
      state.cam3.ty = state.CY;
      state.cam3.dist = clamp(fit / zr, fit * 0.06, fit * 4.5);
    } else if (state.mode === '3d' && m === '2d') {
      var c3 = state.cam3,
        _zr = clamp(fitDist3D() / c3.dist, 0.3, 8),
        k = fitK2D() * _zr;
      state.cam2.k = k;
      state.cam2.x = c3.tx - state.W / (2 * k);
      if (state.cur === 'cast') {
        var _laneF = c3.tz / LANE3D_DEPTH + (TYPE_ORDER.length - 1) / 2;
        state.cam2.y = TOP + _laneF * LANE_H - state.H / (2 * k);
      } else {
        state.cam2.y = state.LH / 2 - state.H / (2 * k);
      }
    }
    state.mode = m;
    perf.mode = m;
    $('stageWrap').classList.toggle('mode-3d', m === '3d');
    document.body.classList.toggle('mode-3d', m === '3d');
    $('mode2d').setAttribute('aria-pressed', m === '2d' ? 'true' : 'false');
    $('mode3d').setAttribute('aria-pressed', m === '3d' ? 'true' : 'false');
    $('stage').setAttribute('aria-hidden', m === '3d' ? 'true' : 'false');
    $('gl').setAttribute('aria-hidden', m === '3d' ? 'false' : 'true');
    try {
      localStorage.setItem(MODE_KEY, m);
    } catch (e) {}
    tip.hidden = true;
    state.glNodesDirty = true;
    state.glEdgesDirty = true;
    resizeCanvases();
    updateZoomLabel();
  }
  function markGLDirtyAll() {
    state.glNodesDirty = true;
    state.glEdgesDirty = true;
  }

  /* ---- trail tray ---- */
  function renderTrailTray() {
    var n = trail.pins.length,
      list = $('trailList'),
      nameEl = $('trailName');
    $('trailCount').textContent = '(' + n + ')';
    $('trailClear').hidden = n === 0;
    $('trailPanel').classList.toggle('has-pins', n > 0);
    if (nameEl && document.activeElement !== nameEl && nameEl.value !== trail.name) nameEl.value = trail.name;
    if (!n) {
      list.innerHTML = '<li class="trail-empty">No pins yet. Open any entry and choose <b>Pin to trail</b>, or press <b>P</b>. Pinned entries get numbered markers. Gold lines join pins that share a link; the dashed line follows pin order. Pins stay when filters change and when you switch 2D or 3D.</li>';
      return;
    }
    var html = '';
    trail.pins.forEach(function (key, i) {
      var e = BYKEY.get(key);
      if (!e) return;
      if (i > 0) {
        var labels = linksBetween(trail.pins[i - 1], key);
        html += '<li class="trail-step' + (labels.length ? ' linked' : '') + '">' + (labels.length ? 'linked: ' + esc(labels.join(' / ')) : 'no direct link') + '</li>';
      }
      html += '<li class="trail-item"><span class="tnum">' + (i + 1) + '</span>' + '<button type="button" class="trail-open" data-open="' + esc(key) + '">' + M.shape(e.type) + '<span>' + esc(M.dispName(e)) + '</span></button>' + '<span class="tctl"><button type="button" class="tbtn" data-pinup="' + i + '" aria-label="Move ' + esc(M.dispName(e)) + ' up"' + (i === 0 ? ' disabled' : '') + '>&#8593;</button>' + '<button type="button" class="tbtn" data-pindown="' + i + '" aria-label="Move ' + esc(M.dispName(e)) + ' down"' + (i === n - 1 ? ' disabled' : '') + '>&#8595;</button>' + '<button type="button" class="tbtn" data-pinrm="' + esc(key) + '" aria-label="Unpin ' + esc(M.dispName(e)) + '">&#215;</button></span></li>';
    });
    list.innerHTML = html;
  }
  function wireTray() {
    var body = $('trailBody'),
      toggle = $('trailToggle');
    toggle.addEventListener('click', function () {
      var open = body.hidden;
      body.hidden = !open;
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $('trailClear').addEventListener('click', function () {
      return pinClear();
    });
    $('trailName').addEventListener('input', function (ev) {
      trail.name = ev.target.value.slice(0, 80);
      saveTrail();
    });
    $('trailPanel').addEventListener('click', function (ev) {
      var open = ev.target.closest('[data-open]');
      if (open) {
        var k = open.getAttribute('data-open');
        if (!state.visible.has(k)) resetFilters(false);
        _select(k, true);
        focusStage();
        return;
      }
      var up = ev.target.closest('[data-pinup]');
      if (up) {
        pinMove(+up.getAttribute('data-pinup'), -1);
        return;
      }
      var dn = ev.target.closest('[data-pindown]');
      if (dn) {
        pinMove(+dn.getAttribute('data-pindown'), 1);
        return;
      }
      var rm = ev.target.closest('[data-pinrm]');
      if (rm) {
        pinToggle(rm.getAttribute('data-pinrm'));
        return;
      }
    });
  }

  /* ---- print block: a readable list of the entries in view ---- */
  function refreshPrint() {
    var el = $('printBlock');
    if (!el) return;
    // the timeline view fills the same print block for its own views
    if (document.body.getAttribute('data-view') === 'timeline') return;
    var list = SORTED.map(function (i) {
      return ENTRIES[i];
    }).filter(function (e) {
      return state.visible.has(e.key);
    });
    var filters = [];
    if (state.types.size !== TYPE_ORDER.length) filters.push('types: ' + (TYPE_ORDER.filter(function (t) {
      return state.types.has(t);
    }).map(function (t) {
      return M.typeName(t);
    }).join(', ') || 'none'));
    if (state.phase !== 'all') filters.push('phase: ' + M.phaseName(state.phase));
    if (state.group !== 'all') filters.push('group: ' + state.group);
    var html = '<h2>the myth web &mdash; entries in view</h2>';
    html += '<p class="print-meta">' + list.length + ' of ' + ENTRIES.length + ' entries, in mythic order' + (filters.length ? ' &middot; ' + esc(filters.join(' &middot; ')) : '') + '. Printed from index.html.</p>';
    html += '<ol class="print-entries">' + list.map(function (e) {
      return '<li><b>' + esc(M.dispName(e)) + '</b> <span>' + esc(M.typeName(e.type)) + ' &middot; ' + esc(M.phaseName(e.phase)) + (e.tag ? ' &mdash; ' + esc(e.tag) : '') + '</span><br><em>Sources: ' + esc(Object.keys(e.src).map(function (k) {
        return M.SRC[k] ? M.SRC[k].short + ' p. ' + e.src[k].join(', ') : k;
      }).join('; ')) + '</em></li>';
    }).join('') + '</ol>';
    el.innerHTML = html;
  }

  /* ---- pointer, wheel and keyboard input ---- */
  function bind2D() {
    var cv = canvas2d,
      ptrs = new Map();
    var drag = null,
      pinch = null;
    var pos = function pos(ev) {
      var r = cv.getBoundingClientRect();
      return {
        x: ev.clientX - r.left,
        y: ev.clientY - r.top
      };
    };
    cv.addEventListener('pointerdown', function (ev) {
      try {
        cv.setPointerCapture(ev.pointerId);
      } catch (e) {}
      var p = pos(ev);
      ptrs.set(ev.pointerId, p);
      if (ptrs.size === 1) {
        drag = {
          x: p.x,
          y: p.y,
          cx: state.cam2.x,
          cy: state.cam2.y,
          moved: false,
          button: ev.button
        };
        cv.classList.add('dragging');
      } else if (ptrs.size === 2) {
        var _ref7 = _toConsumableArray(ptrs.values()),
          a = _ref7[0],
          b = _ref7[1];
        var mx = (a.x + b.x) / 2,
          my = (a.y + b.y) / 2,
          c = state.cam2;
        pinch = {
          k: c.k,
          d0: Math.hypot(a.x - b.x, a.y - b.y) || 1,
          wx: c.x + mx / c.k,
          wy: c.y + my / c.k
        };
        if (drag) drag.moved = true;
      }
    });
    cv.addEventListener('pointermove', function (ev) {
      var p = pos(ev);
      if (ptrs.has(ev.pointerId)) ptrs.set(ev.pointerId, p);
      if (ptrs.size === 2 && pinch) {
        var _ref8 = _toConsumableArray(ptrs.values()),
          a = _ref8[0],
          b = _ref8[1];
        var d = Math.hypot(a.x - b.x, a.y - b.y) || 1,
          mx = (a.x + b.x) / 2,
          my = (a.y + b.y) / 2;
        var c = state.cam2,
          k2 = clamp(pinch.k * d / pinch.d0, fitK2D() * 0.7, 9);
        c.k = k2;
        c.x = pinch.wx - mx / k2;
        c.y = pinch.wy - my / k2;
        updateZoomLabel();
        requestDraw();
        return;
      }
      if (drag) {
        var dx = p.x - drag.x,
          dy = p.y - drag.y;
        if (Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true;
        if (drag.moved) {
          state.cam2.x = drag.cx - dx / state.cam2.k;
          state.cam2.y = drag.cy - dy / state.cam2.k;
          tip.hidden = true;
          requestDraw();
        }
        return;
      }
      if (ev.pointerType === 'touch') return;
      var hit = hit2D(p.x, p.y);
      if (hit !== state.hover) {
        state.hover = hit;
        cv.style.cursor = hit ? 'pointer' : 'grab';
        requestDraw();
      }
      showTip(hit, ev.clientX, ev.clientY);
    });
    var end = function end(ev) {
      if (!ptrs.has(ev.pointerId)) return;
      var p = pos(ev),
        was = drag,
        single = ptrs.size === 1;
      ptrs.delete(ev.pointerId);
      if (ptrs.size === 0) {
        pinch = null;
        if (drag) {
          cv.classList.remove('dragging');
          drag = null;
        }
        if (ev.type === 'pointerup' && single && was && !was.moved && was.button === 0) {
          var hit = hit2D(p.x, p.y);
          if (hit) {
            _select(hit, false);
            focusStage();
          } else if (state.sel) _select(null, false);
        }
      } else if (ptrs.size === 1) {
        var _ref9 = _toConsumableArray(ptrs.values()),
          q = _ref9[0];
        pinch = null;
        drag = {
          x: q.x,
          y: q.y,
          cx: state.cam2.x,
          cy: state.cam2.y,
          moved: true,
          button: -1
        };
        cv.classList.add('dragging');
      }
    };
    cv.addEventListener('pointerup', end);
    cv.addEventListener('pointercancel', end);
    cv.addEventListener('wheel', function (ev) {
      ev.preventDefault();
      var p = pos(ev);
      var dy = ev.deltaMode === 1 ? ev.deltaY * 18 : ev.deltaY;
      zoomAt2D(Math.exp(-clamp(dy, -240, 240) * 0.0016), p.x, p.y);
      tip.hidden = true;
    }, {
      passive: false
    });
    cv.addEventListener('dblclick', function (ev) {
      var p = pos(ev);
      zoomAt2D(1.8, p.x, p.y);
    });
    cv.addEventListener('pointerleave', function () {
      if (!drag) {
        if (state.hover) {
          state.hover = null;
          requestDraw();
        }
        tip.hidden = true;
      }
    });
  }
  function bind3D() {
    var cv = glCanvas,
      ptrs = new Map();
    var drag = null,
      pinch = null;
    var pos = function pos(ev) {
      var r = cv.getBoundingClientRect();
      return {
        x: ev.clientX - r.left,
        y: ev.clientY - r.top
      };
    };
    cv.addEventListener('pointerdown', function (ev) {
      try {
        cv.setPointerCapture(ev.pointerId);
      } catch (e) {}
      var p = pos(ev);
      ptrs.set(ev.pointerId, p);
      if (ptrs.size === 1) {
        var orbit = ev.shiftKey || ev.altKey || ev.button === 2 || ev.button === 1;
        drag = {
          lx: p.x,
          ly: p.y,
          x: p.x,
          y: p.y,
          moved: false,
          orbit: orbit,
          button: ev.button
        };
        cv.classList.add('dragging');
      } else if (ptrs.size === 2) {
        var _ref0 = _toConsumableArray(ptrs.values()),
          a = _ref0[0],
          b = _ref0[1];
        pinch = {
          d: Math.hypot(a.x - b.x, a.y - b.y) || 1,
          mx: (a.x + b.x) / 2,
          my: (a.y + b.y) / 2
        };
        if (drag) drag.moved = true;
      }
    });
    cv.addEventListener('pointermove', function (ev) {
      var p = pos(ev);
      if (ptrs.has(ev.pointerId)) ptrs.set(ev.pointerId, p);
      if (ptrs.size === 2 && pinch) {
        var _ref1 = _toConsumableArray(ptrs.values()),
          a = _ref1[0],
          b = _ref1[1];
        var d = Math.hypot(a.x - b.x, a.y - b.y) || 1,
          mx = (a.x + b.x) / 2,
          my = (a.y + b.y) / 2;
        zoomAt3D(pinch.d / d, mx, my);
        pan3D(mx - pinch.mx, my - pinch.my);
        pinch.d = d;
        pinch.mx = mx;
        pinch.my = my;
        requestDraw();
        return;
      }
      if (drag) {
        var dx = p.x - drag.lx,
          dy = p.y - drag.ly;
        drag.lx = p.x;
        drag.ly = p.y;
        if (Math.abs(p.x - drag.x) + Math.abs(p.y - drag.y) > 5) drag.moved = true;
        if (drag.moved) {
          if (drag.orbit) {
            var c = state.cam3;
            c.yaw += dx * 0.006;
            c.pitch = clamp(c.pitch - dy * 0.004, 0.04, 1.15);
            requestDraw();
          } else {
            pan3D(dx, dy);
            requestDraw();
          }
          tip.hidden = true;
        }
        return;
      }
      if (ev.pointerType === 'touch') return;
      var hit = hit3D(p.x, p.y);
      if (hit !== state.hover) {
        state.hover = hit;
        cv.style.cursor = hit ? 'pointer' : 'grab';
        requestDraw();
      }
      showTip(hit, ev.clientX, ev.clientY);
    });
    var end = function end(ev) {
      if (!ptrs.has(ev.pointerId)) return;
      var p = pos(ev),
        was = drag,
        single = ptrs.size === 1;
      ptrs.delete(ev.pointerId);
      if (ptrs.size === 0) {
        pinch = null;
        if (drag) {
          cv.classList.remove('dragging');
          drag = null;
        }
        if (ev.type === 'pointerup' && single && was && !was.moved && !was.orbit && was.button === 0) {
          var hit = hit3D(p.x, p.y);
          if (hit) _select(hit, false);else if (state.sel) _select(null, false);
        }
      } else if (ptrs.size === 1) {
        var _ref10 = _toConsumableArray(ptrs.values()),
          q = _ref10[0];
        pinch = null;
        drag = {
          lx: q.x,
          ly: q.y,
          x: q.x,
          y: q.y,
          moved: true,
          orbit: was ? was.orbit : false,
          button: -1
        };
        cv.classList.add('dragging');
      }
    };
    cv.addEventListener('pointerup', end);
    cv.addEventListener('pointercancel', end);
    cv.addEventListener('wheel', function (ev) {
      ev.preventDefault();
      var p = pos(ev);
      var dy = ev.deltaMode === 1 ? ev.deltaY * 18 : ev.deltaY;
      zoomAt3D(Math.exp(clamp(dy, -240, 240) * 0.0016), p.x, p.y);
      tip.hidden = true;
    }, {
      passive: false
    });
    cv.addEventListener('dblclick', function (ev) {
      var p = pos(ev);
      zoomAt3D(0.55, p.x, p.y);
    });
    cv.addEventListener('pointerleave', function () {
      if (!drag) {
        if (state.hover) {
          state.hover = null;
          requestDraw();
        }
        tip.hidden = true;
      }
    });
    cv.addEventListener('contextmenu', function (ev) {
      return ev.preventDefault();
    });
  }
  function centerHit() {
    if (state.mode === '3d') {
      var best = null,
        bd = Infinity;
      var cx = state.W / 2,
        cy = state.H / 2;
      for (var i = 0; i < N; i++) {
        if (state.visArr[i] !== 1 || projZ[i] < NEAR) continue;
        var dx = projX[i] - cx,
          dy = projY[i] - cy,
          d = dx * dx + dy * dy;
        if (d < bd) {
          bd = d;
          best = ENTRIES[i].key;
        }
      }
      return best;
    }
    return hit2D(state.W / 2, state.H / 2);
  }
  function bindKeys() {
    $('stageWrap').addEventListener('keydown', function (ev) {
      if (ev.target.closest && ev.target.closest('input,select,textarea')) return;
      var key = ev.key;
      if (key === 'ArrowLeft' || key === 'ArrowRight' || key === 'ArrowUp' || key === 'ArrowDown') {
        ev.preventDefault();
        var step = ev.shiftKey ? 160 : 70;
        if (state.mode === '3d') {
          pan3D((key === 'ArrowLeft' ? 1 : key === 'ArrowRight' ? -1 : 0) * step, (key === 'ArrowUp' ? 1 : key === 'ArrowDown' ? -1 : 0) * step);
          requestDraw();
        } else {
          var c = state.cam2;
          c.x += (key === 'ArrowLeft' ? -1 : key === 'ArrowRight' ? 1 : 0) * step / c.k;
          c.y += (key === 'ArrowUp' ? -1 : key === 'ArrowDown' ? 1 : 0) * step / c.k;
          requestDraw();
        }
        return;
      }
      if (key === '+' || key === '=') {
        ev.preventDefault();
        if (state.mode === '3d') zoomAt3D(0.8, state.W / 2, state.H / 2);else zoomAt2D(1.25, state.W / 2, state.H / 2);
        return;
      }
      if (key === '-' || key === '_') {
        ev.preventDefault();
        if (state.mode === '3d') zoomAt3D(1.25, state.W / 2, state.H / 2);else zoomAt2D(0.8, state.W / 2, state.H / 2);
        return;
      }
      if (key === '0') {
        ev.preventDefault();
        resetView();
        return;
      }
      if (key === 'R' || key === 'r') {
        ev.preventDefault();
        if (state.mode === '3d') reset3D();else fit2D();
        return;
      }
      if (key === '[' || key === ']') {
        if (state.mode === '3d') {
          ev.preventDefault();
          orbit3D(key === '[' ? -0.22 : 0.22, 0, 0);
        }
        return;
      }
      if (key === 'Enter') {
        ev.preventDefault();
        var k = state.sel || centerHit();
        if (k) {
          if (!state.visible.has(k)) resetFilters(false);
          _select(k, !state.sel);
        }
        return;
      }
      if (key === 'Escape') {
        if (state.sel) _select(null, false);else closeDrawer();
        return;
      }
      if (key === 'p' || key === 'P') {
        ev.preventDefault();
        if (state.sel) pinToggle(state.sel);
        return;
      }
    });
  }

  /* ---- toolbar wiring, hash links and start-up ---- */
  function hashKey() {
    var m = (location.hash || '').match(/^#e=(.+)$/);
    if (!m) return null;
    try {
      var k = decodeURIComponent(m[1]);
      return BYKEY.has(k) ? k : null;
    } catch (e) {
      return null;
    }
  }
  function jumpTo(key, zoomRatio) {
    if (!BYKEY.has(key)) return;
    if (!state.visible.has(key)) resetFilters(false);
    _select(key, false);
    centerOnSelection(zoomRatio || 1.5);
    focusStage();
  }
  function wireToolbar() {
    $('mode2d').addEventListener('click', function () {
      return _setMode('2d');
    });
    $('mode3d').addEventListener('click', function () {
      return _setMode('3d');
    });
    $('zoomIn').addEventListener('click', function () {
      if (state.mode === '3d') zoomAt3D(0.8, state.W / 2, state.H / 2);else zoomAt2D(1.3, state.W / 2, state.H / 2);
    });
    $('zoomOut').addEventListener('click', function () {
      if (state.mode === '3d') zoomAt3D(1.25, state.W / 2, state.H / 2);else zoomAt2D(1 / 1.3, state.W / 2, state.H / 2);
    });
    $('fitBtn').addEventListener('click', resetView);
    $('orbitL').addEventListener('click', function () {
      return orbit3D(-0.25, 0, 0);
    });
    $('orbitR').addEventListener('click', function () {
      return orbit3D(0.25, 0, 0);
    });
    $('tiltU').addEventListener('click', function () {
      return orbit3D(0, 0.08, 0);
    });
    $('tiltD').addEventListener('click', function () {
      return orbit3D(0, -0.08, 0);
    });
    $('resetCam').addEventListener('click', reset3D);
    $('printBtn').addEventListener('click', function () {
      refreshPrint();
      window.print();
    });
    $('resetFilters').addEventListener('click', function () {
      return resetFilters(true);
    });
    if ($('arrangeType')) $('arrangeType').addEventListener('click', function () {
      return setArrange('type');
    });
    if ($('arrangeStory')) $('arrangeStory').addEventListener('click', function () {
      return setArrange('story');
    });
    if ($('focusWiden')) $('focusWiden').addEventListener('click', function () {
      widen();
      try {
        history.replaceState(null, '', location.pathname + location.search + '#web');
      } catch (e) {}
    });
    $('qClear').addEventListener('click', function () {
      $('q').value = '';
      $('q').focus();
      $('suggest').hidden = true;
    });
    $('listWrap').addEventListener('toggle', renderList);
    $('visList').addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-key]');
      if (b) jumpTo(b.getAttribute('data-key'), 1.5);
    });
    M.makeSearch($('q'), $('suggest'), function (key) {
      return jumpTo(key, 1.5);
    });
    window.addEventListener('hashchange', function () {
      var k = hashKey();
      if (k) jumpTo(k, 1.5);
    });
    window.addEventListener('beforeprint', refreshPrint);
  }
  function init() {
    homeHTML = detail.innerHTML;
    if (isMobile()) detail.setAttribute('aria-hidden', 'true');
    buildControls();
    wireTray();
    wireToolbar();
    bind2D();
    bind3D();
    bindKeys();
    if (M.wireNotes) M.wireNotes();
    var savedA = null;
    try {
      savedA = localStorage.getItem(ARRANGE_KEY);
    } catch (e) {}
    state.arrange = savedA === 'story' ? 'story' : 'type';
    applyLayout(state.arrange);
    resizeCanvases();
    fit2D();
    state.mode = '2d';
    rebuildTrail();
    refreshVisible();
    renderTrailTray();
    var saved = null;
    try {
      saved = localStorage.getItem(MODE_KEY);
    } catch (e) {}
    if (saved === '3d' && initGL()) {
      _setMode('3d', true);
      reset3D();
    }
    if (trail.pins.length) {
      var b = $('trailBody'),
        _t7 = $('trailToggle');
      b.hidden = false;
      _t7.setAttribute('aria-expanded', 'true');
    }
    updateZoomLabel();
    updateStats();
    var hk = hashKey();
    if (hk) {
      _select(hk, false);
      centerOnSelection(1.6);
    }
    window.addEventListener('resize', M.debounce(function () {
      var wasFit = state.mode === '3d' ? zoomRatio3D() <= 1.05 : zoomRatio2D() <= 1.05;
      resizeCanvases();
      if (wasFit) {
        if (state.mode === '3d') state.cam3.dist = fitDist3D();else setFitCam2D();
      }
      updateZoomLabel();
      requestDraw();
    }, 120));
    perf.initMs = +now().toFixed(1);
    perf.mode = state.mode;
    window.__mythPerf = perf;
    window.__mythDebug = {
      mode: function mode() {
        return state.mode;
      },
      labels: function labels() {
        return state.labels.slice();
      },
      pins: function pins() {
        return trail.pins.slice();
      },
      zoomRatio: function zoomRatio() {
        return state.mode === '3d' ? zoomRatio3D() : zoomRatio2D();
      },
      sel: function sel() {
        return state.sel;
      },
      pin: pinToggle,
      focus: focusKeys,
      widen: widen,
      jump: jumpTo,
      show: showWeb,
      refreshPrint: refreshPrint,
      arrange: function arrange() {
        return state.cur;
      },
      setArrange: setArrange,
      storyOf: function storyOf(k) {
        if (!BYKEY.has(k)) return null;
        return STORY.stationOf[k] === undefined ? -1 : STORY.stationOf[k];
      },
      storyCount: function storyCount() {
        return STORY.stations.length;
      },
      restKeys: function restKeys() {
        return STORY.rest.map(function (i) {
          return ENTRIES[i].key;
        });
      },
      zones: function zones() {
        var zs = state.zones || [];
        return zs.map(function (z) {
          return { kind: z.kind, type: z.type || null, name: z.name, count: z.count, index: z.index || 0, x: z.x, y: z.y, w: z.w, h: z.h };
        });
      },
      layoutSize: function layoutSize() {
        return { cur: state.cur, LW: state.LW, LH: state.LH, LD: state.LD };
      },
      labelRects: function labelRects() {
        return perf.lastLabelRects.map(function (r) {
          return { x: r.x, y: r.y, w: r.w, h: r.h };
        });
      },
      focusLabel: function focusLabel() {
        return state.focus ? state.focusLabel : null;
      },
      focusSize: function focusSize() {
        return state.focus ? state.focus.size : null;
      },
      select: function select(k, c) {
        return _select(k, !!c);
      },
      setMode: function setMode(m) {
        return _setMode(m);
      },
      project: function project(k) {
        var i = IDX.get(k);
        return i === undefined ? null : {
          x: state.mode === '3d' ? projX[i] : sxA[i],
          y: state.mode === '3d' ? projY[i] : syA[i],
          z: state.mode === '3d' ? projZ[i] : 0,
          r: state.mode === '3d' ? projR[i] : rad[i] * radiusScale2D(state.cam2.k)
        };
      }
    };
    requestDraw();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);else init();
})();