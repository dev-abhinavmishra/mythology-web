/* Myth library, myth reader and figure pages for index.html. ES5 syntax. */
(function () {
  'use strict';

  var M = window.MYTH;
  var MYDATA = window.MYTHS || { meta: { cycles: [], count: 0, sections: 0, words: 0, depth: {} }, myths: {} };
  var MY = MYDATA.myths || {};
  var CYCLES = MYDATA.meta.cycles || [];
  var DEPTH = MYDATA.meta.depth || {};
  var esc = M.esc, norm = M.norm, BYKEY = M.BYKEY, SRC = M.SRC, RELS = M.RELS;
  var $ = function (id) { return document.getElementById(id); };
  var ESC = esc;
  var HAY = {};
  var CYCLE_BY = {};
  CYCLES.forEach(function (c) { CYCLE_BY[c.key] = c; });

  function enc(s) { return encodeURIComponent(String(s)); }
  function dec(s) {
    try { return decodeURIComponent(String(s)); } catch (e) { return String(s); }
  }
  function cycleOf(key) { return MY[key] ? MY[key].cycle : ''; }
  function cycleName(key) { return CYCLE_BY[key] ? CYCLE_BY[key].name : key; }
  function entryOf(key) { return BYKEY.get(key) || null; }
  function entryHref(key) {
    var e = BYKEY.get(key);
    return (e && e.type === 'myth') ? '#m=' + enc(key) : '#f=' + enc(key);
  }
  function shapeOf(type) { return M.shape(type); }

  /* Greek title first, Roman title beside it when a lead figure has a Roman name. */
  function romanTitle(key) {
    var m = MY[key], e = BYKEY.get(key);
    if (!m || !e) return '';
    var t = e.title, out = '';
    (m.lead || []).forEach(function (lk) {
      if (out) return;
      var le = BYKEY.get(lk);
      if (!le || !le.romanName) return;
      if (norm(le.title) === norm(le.romanName)) return;
      var i = t.indexOf(le.title);
      if (i === -1) return;
      var cand = t.slice(0, i) + le.romanName + t.slice(i + le.title.length);
      if (norm(cand) !== norm(t)) out = cand;
    });
    return out;
  }

  function dispNames(keys) {
    var out = [];
    (keys || []).forEach(function (k) {
      var e = BYKEY.get(k);
      if (e) out.push(M.dispName(e));
    });
    return out;
  }

  /* ---- inline links and text ---- */
  var LINK_RE = /\[\[([^\[\]|]+)(?:\|([^\[\]]*))?\]\]/g;

  function renderInline(text) {
    var s = String(text == null ? '' : text), out = '', last = 0, m;
    LINK_RE.lastIndex = 0;
    while ((m = LINK_RE.exec(s))) {
      out += esc(s.slice(last, m.index));
      var k = m[1].trim(), label = (m[2] || '').trim(), e = BYKEY.get(k);
      if (!e) out += esc(label || k);
      else {
        var shown = label || M.dispName(e);
        out += '<a class="ilink" href="' + entryHref(k) + '" title="' + esc(M.typeName(e.type)) + '">' + esc(shown) + '</a>';
      }
      last = m.index + m[0].length;
    }
    out += esc(s.slice(last));
    return out;
  }
  function renderParas(text) {
    return String(text || '').split(/\n\s*\n/).map(function (p) {
      var t = p.trim();
      return t ? '<p>' + renderInline(t) + '</p>' : '';
    }).join('');
  }
  function plainText(text) {
    return String(text || '').replace(LINK_RE, function (a, k, lbl) {
      var e = BYKEY.get(k.trim());
      if (lbl) return lbl;
      return e ? M.dispName(e) : k;
    });
  }
  function alsoHTML(e) {
    return (e.also || []).map(function (a) {
      var s = SRC[a[0]];
      return '<blockquote class="quote">' + esc(a[2]) + '<cite>' + esc(s ? s.short : a[0]) + ', p. ' + esc(a[1]) + '</cite></blockquote>';
    }).join('');
  }

  /* ---- sources ---- */
  function citeText(c) {
    var s = SRC[c.key] || { short: c.short || c.key };
    var pages = c.pages || [];
    var out = esc(s.short) + (c.key === 'mnotes' ? ' ch. ' : ' p. ') + esc(pages.join(', '));
    if (c.chapters && c.chapters.length) {
      out += ' &middot; ch. ' + c.chapters.map(function (ch) {
        return ch.n + ' (' + esc(ch.name) + ')';
      }).join(', ');
    }
    return out;
  }
  function citationsHTML(m) {
    return '<div class="src-list">' + (m.citations || []).map(function (c) {
      var s = SRC[c.key] || {};
      return '<span class="src-chip" title="' + esc(s.file || c.key) + '"><b>' + esc(s.short || c.short || c.key) + '</b> ' +
        (c.key === 'mnotes' ? 'ch. ' : 'p. ') + esc((c.pages || []).join(', ')) +
        (c.chapters && c.chapters.length ? ' &middot; ch. ' + c.chapters.map(function (ch) { return ch.n + ' (' + esc(ch.name) + ')'; }).join(', ') : '') +
        '</span>';
    }).join('') + '</div>';
  }

  /* ---- helpers for search and filters ---- */
  function castKeys(m) {
    var ks = [];
    (m.cast || []).forEach(function (c) { if (ks.indexOf(c[0]) === -1) ks.push(c[0]); });
    (m.lead || []).forEach(function (k) { if (ks.indexOf(k) === -1) ks.push(k); });
    (m.places || []).forEach(function (k) { if (ks.indexOf(k) === -1) ks.push(k); });
    if (ks.indexOf(m.key) === -1) ks.push(m.key);
    return ks;
  }
  function srcKeys(m) {
    var ks = [];
    (m.citations || []).forEach(function (c) { if (ks.indexOf(c.key) === -1) ks.push(c.key); });
    return ks;
  }
  function mythHay(key) {
    if (HAY[key]) return HAY[key];
    var m = MY[key], e = BYKEY.get(key), parts = [];
    if (!m || !e) { HAY[key] = ''; return ''; }
    parts.push(e.title, m.hook || '', m.cycle, cycleName(m.cycle), romanTitle(key) || '');
    (e.aka || []).forEach(function (a) { parts.push(a); });
    (m.lead || []).forEach(function (k) {
      var le = BYKEY.get(k);
      if (le) { parts.push(le.title, le.romanName || ''); (le.aka || []).forEach(function (a) { parts.push(a); }); }
    });
    (m.cast || []).forEach(function (c) {
      var ce = BYKEY.get(c[0]);
      if (ce) { parts.push(ce.title, ce.romanName || ''); (ce.aka || []).forEach(function (a) { parts.push(a); }); }
      parts.push(c[1] || '');
    });
    (m.places || []).forEach(function (pk) {
      var pe = BYKEY.get(pk);
      if (pe) { parts.push(pe.title, pe.romanName || ''); }
    });
    (m.terms || []).forEach(function (t) {
      var te = BYKEY.get(t[0]);
      if (te) parts.push(te.title, te.romanName || '');
      parts.push(t[1] || '');
    });
    (m.sections || []).forEach(function (s) { parts.push(s.title || '', plainText(s.text || '')); });
    (m.variants || []).forEach(function (v) { parts.push(plainText(v.text || '')); });
    HAY[key] = norm(parts.join(' '));
    return HAY[key];
  }

  /* ---- library state and rendering ---- */
  var lib = { q: '', cycle: 'all', figure: 'all', place: 'all', source: 'all' };
  var INIT = false;

  function matches(key) {
    var m = MY[key], e = BYKEY.get(key);
    if (!m || !e) return false;
    if (lib.cycle !== 'all' && m.cycle !== lib.cycle) return false;
    if (lib.figure !== 'all') {
      var okFig = false;
      (m.cast || []).forEach(function (c) { if (c[0] === lib.figure) okFig = true; });
      if (!okFig) return false;
    }
    if (lib.place !== 'all' && (m.places || []).indexOf(lib.place) === -1) return false;
    if (lib.source !== 'all' && srcKeys(m).indexOf(lib.source) === -1) return false;
    if (lib.q) {
      var words = norm(lib.q).split(/\s+/).filter(function (w) { return w; });
      var hay = mythHay(key);
      for (var i = 0; i < words.length; i++) {
        if (hay.indexOf(words[i]) === -1) return false;
      }
    }
    return true;
  }

  function buildFilterOptions() {
    var figCount = {}, placeCount = {}, srcCount = {};
    Object.keys(MY).forEach(function (key) {
      var m = MY[key];
      (m.cast || []).forEach(function (c) { figCount[c[0]] = (figCount[c[0]] || 0) + 1; });
      (m.places || []).forEach(function (p) { placeCount[p] = (placeCount[p] || 0) + 1; });
      srcKeys(m).forEach(function (s) { srcCount[s] = (srcCount[s] || 0) + 1; });
    });
    var fig = Object.keys(figCount).filter(function (k) { return BYKEY.get(k); }).sort(function (a, b) {
      return figCount[b] - figCount[a] || M.dispName(BYKEY.get(a)).localeCompare(M.dispName(BYKEY.get(b)));
    });
    var figSel = $('libFig');
    if (figSel) {
      figSel.innerHTML = '<option value="all">All figures (' + fig.length + ')</option>' + fig.map(function (k) {
        var e = BYKEY.get(k);
        return '<option value="' + esc(k) + '">' + esc(M.dispName(e)) + ' (' + figCount[k] + ')</option>';
      }).join('');
    }
    var place = Object.keys(placeCount).filter(function (k) { return BYKEY.get(k); }).sort(function (a, b) {
      return placeCount[b] - placeCount[a] || M.dispName(BYKEY.get(a)).localeCompare(M.dispName(BYKEY.get(b)));
    });
    var placeSel = $('libPlace');
    if (placeSel) {
      placeSel.innerHTML = '<option value="all">All places (' + place.length + ')</option>' + place.map(function (k) {
        var e = BYKEY.get(k);
        return '<option value="' + esc(k) + '">' + esc(M.dispName(e)) + ' (' + placeCount[k] + ')</option>';
      }).join('');
    }
    var srcSel = $('libSource');
    if (srcSel) {
      var srcKeysAll = Object.keys(srcCount).sort(function (a, b) {
        return srcCount[b] - srcCount[a] || a.localeCompare(b);
      });
      srcSel.innerHTML = '<option value="all">All sources (' + srcKeysAll.length + ')</option>' + srcKeysAll.map(function (k) {
        var s = SRC[k];
        return '<option value="' + esc(k) + '">' + esc(s ? s.short : k) + ' (' + srcCount[k] + ')</option>';
      }).join('');
    }
    var chips = $('libCycleChips');
    if (chips) {
      chips.innerHTML = '<button type="button" class="chip" data-cycle="all" aria-pressed="' + (lib.cycle === 'all') + '">All cycles <span class="count">' + MYDATA.meta.count + '</span></button>' +
        CYCLES.map(function (c) {
          return '<button type="button" class="chip" data-cycle="' + esc(c.key) + '" aria-pressed="' + (lib.cycle === c.key) + '">' + esc(c.name) + ' <span class="count">' + c.myths.length + '</span></button>';
        }).join('');
    }
  }

  function syncFilters() {
    var chips = $('libCycleChips');
    if (chips) {
      var btns = chips.querySelectorAll('[data-cycle]');
      for (var i = 0; i < btns.length; i++) {
        btns[i].setAttribute('aria-pressed', btns[i].getAttribute('data-cycle') === lib.cycle ? 'true' : 'false');
      }
    }
    if ($('libFig')) $('libFig').value = lib.figure;
    if ($('libPlace')) $('libPlace').value = lib.place;
    if ($('libSource')) $('libSource').value = lib.source;
    if ($('libQ') && $('libQ').value !== lib.q) $('libQ').value = lib.q;
  }

  function mythCard(key) {
    var m = MY[key], e = BYKEY.get(key);
    var rt = romanTitle(key);
    var srcs = (m.citations || []).map(function (c) {
      var s = SRC[c.key] || { short: c.short || c.key };
      return s.short;
    });
    var d = DEPTH[key] || { sections: (m.sections || []).length, words: 0 };
    return '<a class="myth-card panel" href="#m=' + enc(key) + '" data-myth="' + esc(key) + '">' +
      '<span class="mc-top">' + shapeOf('myth') + '<span class="mc-cycle">' + esc(cycleName(m.cycle)) + '</span></span>' +
      '<h3 class="mc-title">' + esc(e.title) + '</h3>' +
      (rt ? '<span class="mc-roman">Roman: ' + esc(rt) + '</span>' : '') +
      '<p class="mc-hook">' + esc(m.hook || '') + '</p>' +
      '<p class="mc-figs"><span class="tag-label">Figures</span> ' + esc(dispNames((m.lead && m.lead.length ? m.lead : (m.cast || []).slice(0, 3).map(function (c) { return c[0]; }))).join(', ')) + '</p>' +
      '<span class="mc-meta">' + d.sections + ' sections &middot; ' + (srcs.length ? 'sources: ' + esc(srcs.join(', ')) : 'sources listed in the story') + '</span>' +
      '</a>';
  }

  function renderLibrary() {
    var box = $('libResults');
    if (!box) return;
    var total = 0, shown = 0;
    Object.keys(MY).forEach(function (k) { total++; if (matches(k)) shown++; });
    var html = '';
    var any = false;
    CYCLES.forEach(function (c, ci) {
      if (lib.cycle !== 'all' && c.key !== lib.cycle) return;
      var keys = c.myths.filter(matches);
      if (!keys.length) return;
      any = true;
      html += '<section class="cycle-block" id="cycle-' + esc(c.key) + '" aria-label="' + esc(c.name) + '">' +
        '<div class="cycle-head"><div><div class="eyebrow">Cycle ' + (ci + 1) + ' of ' + CYCLES.length + '</div>' +
        '<h2>' + esc(c.name) + '</h2><p>' + esc(c.blurb) + '</p></div>' +
        '<span class="cycle-count">' + keys.length + ' myth' + (keys.length === 1 ? '' : 's') + '</span></div>' +
        '<div class="myth-grid">' + keys.map(mythCard).join('') + '</div></section>';
    });
    if (!any) {
      html = '<div class="panel lib-empty"><b>No myths match these filters.</b><p>Try another name, or reset the cycle, figure, place and source filters.</p>' +
        '<button type="button" class="btn small" data-lib-reset>Reset filters</button></div>';
    }
    box.innerHTML = html;
    if ($('libCount')) {
      $('libCount').textContent = shown === total ? total + ' myths in ' + CYCLES.length + ' cycles' :
        'Showing ' + shown + ' of ' + total + ' myths';
    }
    syncFilters();
  }

  /* ---- myth reader ---- */
  function castListHTML(m) {
    return '<ul class="cast-list">' + (m.cast || []).map(function (c) {
      var e = BYKEY.get(c[0]);
      if (!e) return '';
      return '<li class="cast-row"><a class="cast-link" href="' + entryHref(c[0]) + '">' + shapeOf(e.type) +
        '<span>' + esc(M.dispName(e)) + '</span></a><span class="cast-role">' + esc(c[1]) + '</span></li>';
    }).join('') + '</ul>';
  }
  function placeChipsHTML(m) {
    if (!(m.places || []).length) return '<p class="small muted">No places are listed for this myth.</p>';
    return '<div class="chips">' + m.places.map(function (pk) {
      var e = BYKEY.get(pk);
      if (!e) return '';
      return '<a class="chip chip-link" href="#f=' + enc(pk) + '">' + shapeOf(e.type) + esc(M.dispName(e)) + '</a>';
    }).join('') + '</div>';
  }
  function termsHTML(m) {
    if (!(m.terms || []).length) return '<p class="small muted">No key terms are listed for this myth.</p>';
    return '<dl class="term-list">' + m.terms.map(function (t) {
      var e = BYKEY.get(t[0]);
      var name = e ? '<a class="ilink" href="' + entryHref(t[0]) + '">' + esc(M.dispName(e)) + '</a>' : esc(t[0]);
      return '<dt>' + name + '</dt><dd>' + esc(t[1] || '') + '</dd>';
    }).join('') + '</dl>';
  }
  function variantsHTML(m) {
    if (!(m.variants || []).length) return '';
    return '<ul class="variant-list">' + m.variants.map(function (v) {
      var cite = '';
      if (v.src) {
        var s = SRC[v.src] || { short: v.src };
        cite = '<cite>' + esc(s.short) + (v.src === 'mnotes' ? ', ch. ' : ', p. ') + esc(v.page) + '</cite>';
      }
      return '<li class="variant-item">' + renderParas(v.text || '') + cite + '</li>';
    }).join('') + '</ul>';
  }
  function nextInCycle(key) {
    var m = MY[key];
    if (!m) return null;
    var c = CYCLE_BY[m.cycle];
    if (!c) return null;
    var i = c.myths.indexOf(key);
    if (i === -1) return null;
    return i + 1 < c.myths.length ? c.myths[i + 1] : null;
  }
  function relatedMyths(key) {
    var m = MY[key];
    if (!m) return [];
    var mine = (m.cast || []).map(function (c) { return c[0]; });
    var next = nextInCycle(key);
    var out = [];
    Object.keys(MY).forEach(function (mk) {
      if (mk === key || mk === next) return;
      var o = MY[mk];
      var shared = 0;
      (o.cast || []).forEach(function (c) { if (mine.indexOf(c[0]) !== -1) shared++; });
      var sameCycle = o.cycle === m.cycle ? 1 : 0;
      var score = shared * 3 + sameCycle * 2;
      if (score >= 6 || (sameCycle && out.length < 4)) out.push({ key: mk, score: score, order: o.order, id: o.id });
    });
    out.sort(function (a, b) { return b.score - a.score || a.order - b.order || a.id - b.id; });
    var picked = [];
    // at most two from the same cycle as the myth, then the best shared-cast myths
    var same = 0;
    out.forEach(function (x) {
      if (picked.length >= 4) return;
      if (MY[x.key].cycle === m.cycle) {
        if (same >= 2) return;
        same++;
      }
      picked.push(x.key);
    });
    return picked;
  }

  function renderMyth(key) {
    var box = $('viewMyth');
    if (!box) return;
    var m = MY[key], e = BYKEY.get(key);
    if (!m || !e) {
      box.innerHTML = '<div class="panel lib-empty"><b>Myth not found.</b><p>There is no retelling for \u201c' + esc(key) + '\u201d.</p>' +
        '<a class="btn small" href="#lib">Back to the myth library</a></div>';
      return;
    }
    var cyc = CYCLE_BY[m.cycle] || { key: m.cycle, name: m.cycle, myths: [] };
    var rt = romanTitle(key);
    var d = DEPTH[key] || { sections: (m.sections || []).length, words: 0, cast: (m.cast || []).length };
    var lead0 = (m.lead && m.lead[0]) || null;
    var next = nextInCycle(key);
    var rel = relatedMyths(key);
    var acts = (m.sections || []).map(function (s, i) {
      return '<li class="act"><span class="act-n" aria-hidden="true">' + (i + 1) + '</span>' +
        '<div class="act-body"><h3>' + esc(s.title) + '</h3>' + renderParas(s.text) + '</div></li>';
    }).join('');
    var figChips = (m.cast || []).map(function (c) {
      var ce = BYKEY.get(c[0]);
      if (!ce) return '';
      return '<a class="chip chip-link" href="' + entryHref(c[0]) + '">' + shapeOf(ce.type) + esc(M.dispName(ce)) + '</a>';
    }).join('');
    var html =
      '<nav class="crumb" aria-label="Breadcrumb"><a href="#lib">Myth library</a> <span>&rsaquo;</span> ' +
      '<a href="#cycle=' + esc(m.cycle) + '">' + esc(cyc.name) + '</a> <span>&rsaquo;</span> <span>' + esc(e.title) + '</span></nav>' +
      '<header class="reader-head panel">' +
      '<div class="badges"><span class="badge myth">' + shapeOf('myth') + 'Myth</span>' +
      '<span class="badge phase">' + esc(cyc.name) + '</span>' +
      '<span class="badge soft">' + d.sections + ' sections &middot; ' + d.words + ' words</span></div>' +
      '<h2 class="reader-title" id="reader-title" tabindex="-1">' + esc(e.title) + '</h2>' +
      (rt ? '<p class="reader-roman"><span class="tag-label">Roman</span> ' + esc(rt) + '</p>' : '') +
      '<p class="reader-lead"><span class="tag-label">Main figures</span> ' + esc(dispNames(m.lead || []).join(', ')) + '</p>' +
      '<p class="reader-hook">' + esc(m.hook || '') + '</p>' +
      '<div class="reader-actions">' +
      '<a class="btn primary" href="#cast=' + enc(key) + '">See the cast as a web &rarr;</a>' +
      (lead0 ? '<a class="btn small" href="' + entryHref(lead0) + '">Open ' + esc(M.dispName(BYKEY.get(lead0))) + ' &rarr;</a>' : '') +
      '<a class="btn small ghost" href="#cycle=' + esc(m.cycle) + '">All myths in this cycle &rarr;</a>' +
      '</div></header>' +
      '<div class="reader-grid">' +
      '<article class="story panel" aria-label="Retelling">' +
      '<ol class="acts">' + acts + '</ol>' +
      (m.note ? '<p class="thin-note"><b>Depth note:</b> ' + esc(m.note) + '</p>' : '') +
      '<div class="study-note reader-note"><h3 class="tag-label">Study note from the sources</h3>' +
      '<p class="desc">' + esc(e.desc || '') + '</p>' + alsoHTML(e) + '</div>' +
      M.bookHTML(m) +
      '<p class="small muted notes-off-hint">Study notes are hidden. Use the Study notes button in the top bar to show them.</p>' +
      '</article>' +
      '<aside class="reader-side" aria-label="Cast, places, terms, sources and variants">' +
      '<section class="side-block panel"><h3>Cast <span class="count">' + (m.cast || []).length + '</span></h3>' + castListHTML(m) + '</section>' +
      '<section class="side-block panel"><h3>Key places</h3>' + placeChipsHTML(m) + '</section>' +
      '<section class="side-block panel"><h3>Key terms</h3>' + termsHTML(m) + '</section>' +
      '<section class="side-block panel"><h3>Sources</h3>' + citationsHTML(m) + '</section>' +
      ((m.variants || []).length ? '<section class="side-block panel"><h3>Variants and notes</h3>' + variantsHTML(m) + '</section>' : '') +
      '</aside>' +
      '</div>' +
      '<section class="reader-next" aria-label="What to open next">' +
      '<h2 class="subhead">What to open next</h2>' +
      '<div class="next-grid">' +
      '<div class="next-col panel"><h3>Next in ' + esc(cyc.name) + '</h3>' +
      (next ? '<a class="next-card" href="#m=' + enc(next) + '"><span class="mc-cycle">' + shapeOf('myth') + 'Next myth</span><b>' + esc(BYKEY.get(next).title) + '</b><span>' + esc(MY[next].hook || '') + '</span></a>'
        : '<p class="small muted">This is the last myth in the cycle. <a href="#cycle=' + esc(m.cycle) + '">Back to the whole cycle &rarr;</a></p>') +
      '</div>' +
      '<div class="next-col panel"><h3>Related myths</h3>' +
      (rel.length ? rel.map(function (rk) {
        return '<a class="next-card" href="#m=' + enc(rk) + '"><span class="mc-cycle">' + shapeOf('myth') + esc(cycleName(MY[rk].cycle)) + '</span><b>' + esc(BYKEY.get(rk).title) + '</b><span>' + esc(MY[rk].hook || '') + '</span></a>';
      }).join('') : '<p class="small muted">No related retellings are listed yet.</p>') +
      '</div>' +
      '<div class="next-col panel"><h3>Figures in this myth</h3><div class="chips">' + figChips + '</div></div>' +
      '</div></section>';
    box.innerHTML = html;
  }

  /* ---- figure page ---- */
  function familyGroups(key) {
    var order = [], map = {};
    (M.NB.get(key) || []).forEach(function (n) {
      var info = RELS[n.rel];
      if (!info || info.family !== 'family') return;
      var label = n.dir === 1 ? info.out : info.in;
      if (!map[label]) { map[label] = []; order.push(label); }
      if (map[label].indexOf(n.key) === -1) map[label].push(n.key);
    });
    return order.map(function (l) { return [l, map[l]]; });
  }
  function figureMyths(key) {
    var out = [];
    Object.keys(MY).forEach(function (mk) {
      var m = MY[mk], role = null, i;
      for (i = 0; i < (m.cast || []).length; i++) {
        if (m.cast[i][0] === key) { role = m.cast[i][1]; break; }
      }
      if (role === null && (m.places || []).indexOf(key) !== -1) role = 'A key place in this myth';
      if (role === null && (m.lead || []).indexOf(key) !== -1) role = 'Main figure';
      if (role !== null) out.push({ key: mk, role: role });
    });
    (M.NB.get(key) || []).forEach(function (n) {
      var e = BYKEY.get(n.key);
      if (!e || e.type !== 'myth' || !MY[n.key]) return;
      var found = false;
      for (var i = 0; i < out.length; i++) if (out[i].key === n.key) { found = true; break; }
      if (!found) out.push({ key: n.key, role: 'Appears in this myth' });
    });
    out.sort(function (a, b) { return (MY[a.key].order - MY[b.key].order) || (MY[a.key].id - MY[b.key].id); });
    return out;
  }

  function renderFigure(key) {
    var box = $('viewFigure');
    if (!box) return;
    var e = BYKEY.get(key);
    if (!e) {
      box.innerHTML = '<div class="panel lib-empty"><b>Figure not found.</b><p>There is no entry for \u201c' + esc(key) + '\u201d in the notes.</p>' +
        '<a class="btn small" href="#lib">Back to the myth library</a></div>';
      return;
    }
    var fam = familyGroups(key);
    var myths = figureMyths(key);
    var other = M.otherNames(e);
    var famHTML = fam.map(function (g) {
      return '<div class="rel-group"><h3>' + esc(g[0]) + ' <span class="count">' + g[1].length + '</span></h3><div class="link-list">' +
        g[1].map(function (k) {
          var ne = BYKEY.get(k);
          if (!ne) return '';
          return '<a class="link-row" href="' + entryHref(k) + '">' + shapeOf(ne.type) + '<span class="lr-t">' + esc(M.dispName(ne)) + '</span><span class="lr-r">' + esc(M.typeName(ne.type)) + '</span></a>';
        }).join('') + '</div></div>';
    }).join('');
    var label = M.typeName(e.type);
    if (e.domain) label += ' &middot; ' + e.domain;
    if (e.group && norm(e.group) !== norm(M.typeName(e.type)) && norm(e.group) !== norm(M.typeName(e.type) + 's')) label += ' &middot; ' + e.group;
    var html =
      '<nav class="crumb" aria-label="Breadcrumb"><a href="#lib">Myth library</a> <span>&rsaquo;</span> <span>' + esc(M.dispName(e)) + '</span></nav>' +
      '<div class="fig-grid">' +
      '<article class="fig-main panel">' +
      '<div class="badges"><span class="badge ' + esc(e.type) + '">' + shapeOf(e.type) + esc(M.typeName(e.type)) + '</span>' +
      '<span class="badge phase">' + esc(M.phaseName(e.phase)) + '</span></div>' +
      '<h2 class="reader-title" id="figure-title" tabindex="-1">' + esc(M.dispName(e)) + '</h2>' +
      (e.romanName && norm(e.romanName) !== norm(e.title) ? '<p class="reader-roman"><span class="tag-label">Greek and Roman</span> ' + esc(e.title) + ' &middot; ' + esc(e.romanName) + '</p>' : '') +
      (other.length ? '<p class="small muted">Also called: ' + esc(other.join(', ')) + '</p>' : '') +
      '<p class="fig-kind small muted">' + label + '</p>' +
      '<div class="study-note"><h3 class="tag-label">Study note from the sources</h3><p class="desc">' + esc(e.desc || '') + '</p>' + alsoHTML(e) + '</div>' +
      M.bookHTML(e) +
      '<p class="small muted notes-off-hint">Study notes are hidden. Use the Study notes button in the top bar to show them.</p>' +
      '<div class="reader-actions"><a class="btn" href="#around=' + enc(key) + '">See this figure in the cast web &rarr;</a></div>' +
      '<div class="fig-actions">' +
      '<a class="btn small ghost" href="#lib">All myths</a>' +
      '</div>' +
      '</article>' +
      '<aside class="fig-side panel"><h3>Family</h3>' +
      (famHTML || '<p class="small muted">The notes list no family links for this entry.</p>') +
      '<section class="rel-group"><h3>Sources <span class="count">' + Object.keys(e.src || {}).reduce(function (a, k) { return a + e.src[k].length; }, 0) + ' pages</span></h3><div class="src-list">' + M.sourceChips(e) + '</div></section>' +
      '</aside>' +
      '</div>' +
      '<section class="fig-myths" aria-label="Myths this figure appears in">' +
      '<h2 class="subhead">' + (e.type === 'place' ? 'Myths set here' : 'Myths in which ' + esc(M.dispName(e)) + ' appears') + '</h2>' +
      '<p class="subpara">' + (myths.length ? myths.length + ' myth' + (myths.length === 1 ? '' : 's') + ' in the library. Open any one to read the story.' : 'No retold myth lists this entry in its cast yet.') + '</p>' +
      '<div class="fig-myth-grid">' + myths.map(function (x) {
        var me = BYKEY.get(x.key), mm = MY[x.key];
        return '<a class="fig-myth panel" href="#m=' + enc(x.key) + '"><span class="mc-top">' + shapeOf('myth') + '<span class="mc-cycle">' + esc(cycleName(mm.cycle)) + '</span></span>' +
          '<b>' + esc(me.title) + '</b><span class="fm-hook">' + esc(mm.hook || '') + '</span>' +
          '<span class="fm-role"><span class="tag-label">Role</span> ' + esc(x.role) + '</span></a>';
      }).join('') + '</div></section>';
    box.innerHTML = html;
  }

  /* ---- view switching and routes ---- */
  var VIEW_IDS = { lib: 'viewLibrary', myth: 'viewMyth', figure: 'viewFigure', web: 'viewWeb', timeline: 'viewTimeline' };

  function showView(name) {
    Object.keys(VIEW_IDS).forEach(function (v) {
      var el = $(VIEW_IDS[v]);
      if (el) el.hidden = v !== name;
    });
    document.body.setAttribute('data-view', name);
    var nl = $('navLib'), nw = $('navWeb'), nt = $('navTl');
    if (nl) nl.classList.toggle('active', name !== 'web' && name !== 'timeline');
    if (nw) nw.classList.toggle('active', name === 'web');
    if (nt) nt.classList.toggle('active', name === 'timeline');
    var pb = $('printBlock');
    if (pb) pb.innerHTML = '';
    if (name === 'web') {
      var dbg = window.__mythDebug;
      if (dbg && dbg.show) dbg.show();
    }
    // keep the print list current for the active view: the timeline view fills it when it opens
    if (name !== 'timeline' && window.__mythDebug && window.__mythDebug.refreshPrint) window.__mythDebug.refreshPrint();
  }

  var lastRoute = '';

  function route() {
    var h = location.hash || '';
    var dbg = window.__mythDebug;
    var top = true;
    if (h.indexOf('#m=') === 0) {
      var mk = dec(h.slice(3));
      if (!MY[mk] && BYKEY.get(mk)) { routeFigure(mk); return; }
      showView('myth');
      renderMyth(mk);
      document.title = (BYKEY.get(mk) ? BYKEY.get(mk).title : mk) + ' \u2014 ' + M.META.title;
    } else if (h.indexOf('#f=') === 0) {
      var fk = dec(h.slice(3));
      routeFigure(fk);
      return;
    } else if (h.indexOf('#cast=') === 0) {
      var ck = dec(h.slice(6));
      showView('web');
      if (dbg && dbg.focus) {
        var m = MY[ck];
        var label = m && BYKEY.get(ck) ? BYKEY.get(ck).title : ck;
        dbg.focus(m ? castKeys(m) : [], label);
      }
      top = false;
    } else if (h.indexOf('#around=') === 0) {
      var ak = dec(h.slice(8));
      showView('web');
      if (dbg && dbg.focus) {
        var ks = [ak];
        (M.NB.get(ak) || []).forEach(function (n) { ks.push(n.key); });
        var ae = BYKEY.get(ak);
        dbg.focus(ks, ae ? M.dispName(ae) + ' and links' : ak);
      }
      top = false;
    } else if (h.indexOf('#e=') === 0) {
      var ek = dec(h.slice(3));
      showView('web');
      if (dbg && dbg.jump) dbg.jump(ek);
      top = false;
    } else if (h === '#web' || h.indexOf('#web') === 0) {
      if (dbg && dbg.widen) dbg.widen();
      showView('web');
      document.title = 'Cast web \u2014 ' + M.META.title;
      top = false;
    } else if (h === '#timeline' || h.indexOf('#timeline=') === 0) {
      var tl = window.__mythTl;
      var tab = h.indexOf('#timeline=') === 0 ? dec(h.slice(10)) : (tl && tl.last ? tl.last() : 'axis');
      showView('timeline');
      if (tl && tl.open) tl.open(tab);
      document.title = 'Timeline \u2014 ' + M.META.title;
    } else {
      var cyc = 'all';
      if (h.indexOf('#cycle=') === 0) {
        var c = dec(h.slice(7));
        if (CYCLE_BY[c]) cyc = c;
      }
      lib.cycle = cyc;
      showView('lib');
      renderLibrary();
      document.title = 'the myth web \u2014 gods, heroes and myths, linked';
    }
    if (top && lastRoute !== h) window.scrollTo(0, 0);
    lastRoute = h;
  }

  function routeFigure(fk) {
    if (MY[fk] && BYKEY.get(fk) && BYKEY.get(fk).type === 'myth') {
      // figure-style links to a myth open the myth reader
      showView('myth');
      renderMyth(fk);
      document.title = BYKEY.get(fk).title + ' \u2014 ' + M.META.title;
      window.scrollTo(0, 0);
      return;
    }
    showView('figure');
    renderFigure(fk);
    var e = BYKEY.get(fk);
    document.title = (e ? e.title : fk) + ' \u2014 ' + M.META.title;
    window.scrollTo(0, 0);
  }

  /* ---- wiring ---- */
  function resetLib() {
    lib.q = '';
    lib.figure = 'all';
    lib.place = 'all';
    lib.source = 'all';
    lib.cycle = 'all';
    if (location.hash && location.hash !== '#lib') location.hash = '#lib';
    else { renderLibrary(); }
  }

  function wire() {
    var q = $('libQ');
    if (q) {
      M.makeSearch(q, $('libSuggest'), function (key) {
        var e = BYKEY.get(key);
        if (e && e.type === 'myth' && MY[key]) location.hash = '#m=' + enc(key);
        else location.hash = '#f=' + enc(key);
      });
      q.addEventListener('input', M.debounce(function () {
        lib.q = q.value;
        if (lib.q) {
          // typing a search always looks through every cycle
          if (lib.cycle !== 'all') { lib.cycle = 'all'; if (location.hash.indexOf('#cycle=') === 0) { try { history.replaceState(null, '', location.pathname + location.search + '#lib'); } catch (e) {} } }
        }
        renderLibrary();
      }, 110));
    }
    if ($('libQClear')) $('libQClear').addEventListener('click', function () {
      if ($('libQ')) $('libQ').value = '';
      lib.q = '';
      if ($('libSuggest')) $('libSuggest').hidden = true;
      renderLibrary();
      if ($('libQ')) $('libQ').focus();
    });
    if ($('libReset')) $('libReset').addEventListener('click', resetLib);
    if ($('libResults')) $('libResults').addEventListener('click', function (ev) {
      if (ev.target.closest('[data-lib-reset]')) resetLib();
    });
    if ($('libCycleChips')) $('libCycleChips').addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-cycle]');
      if (!b) return;
      var c = b.getAttribute('data-cycle');
      if (c === 'all') {
        lib.cycle = 'all';
        if (location.hash !== '#lib') location.hash = '#lib'; else renderLibrary();
      } else {
        lib.cycle = c;
        if (location.hash !== '#cycle=' + c) location.hash = '#cycle=' + c; else renderLibrary();
      }
    });
    ['libFig', 'libPlace', 'libSource'].forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('change', function () {
        lib.figure = $('libFig').value;
        lib.place = $('libPlace').value;
        lib.source = $('libSource').value;
        renderLibrary();
      });
    });
    window.addEventListener('hashchange', route);
  }

  function init() {
    if (INIT) return;
    INIT = true;
    buildFilterOptions();
    wire();
    route();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  window.__mythLib = {
    route: route,
    openMyth: function (k) { location.hash = '#m=' + enc(k); },
    openFigure: function (k) { location.hash = '#f=' + enc(k); },
    state: function () { return { lib: lib, view: document.body.getAttribute('data-view') }; },
    count: function () {
      var n = 0;
      Object.keys(MY).forEach(function (k) { if (matches(k)) n++; });
      return n;
    }
  };
})();
