"""Build index.html: the myth library (home), myth reader, figure pages, and the cast web.

Views (hash routes, single offline file):
  #lib / #cycle=<key>   the library: all myths in cycles, search and filters
  #m=<myth key>         the myth reader
  #f=<entry key>        the figure page
  #web                  the cast web (support view), everything visible
  #cast=<myth key>      the cast web focused on a myth's cast
  #around=<entry key>   the cast web focused on a figure and its links
  #e=<entry key>        legacy deep link: the cast web with that entry open
"""
import json
from build_common import ROOT, asset, load_data, data_script, js_json, esc

OUT = ROOT / "index.html"

# ---- the Timeline view (the old timeline page, now one view of this page) ----
TL_TABS = [("axis", "Axis"), ("list", "List"), ("phases", "Phases"), ("genealogy", "Genealogy"),
           ("groups", "Groups"), ("types", "Types"), ("connections", "Connections")]


def tl_tabs_html():
    out = []
    for i, (k, name) in enumerate(TL_TABS, 1):
        sel = ' aria-selected="true"' if k == "axis" else ' aria-selected="false" tabindex="-1"'
        out.append(f'<button type="button" class="tab" role="tab" id="tab-{k}" data-view="{k}" aria-controls="view-{k}"{sel}>{esc(name)} <span class="tnum">{i}</span></button>')
    return "".join(out)


def tl_axis_view():
    return (
        '<section class="view active" id="view-axis" role="tabpanel" aria-labelledby="tab-axis">'
        '<div class="view-head"><div><h2>The axis of mythic time</h2>'
        '<p>One row per entry type, read from left to right in mythic order. The six phases run from Creation and the Titans '
        'to Rome and after. Within each phase, entries stand in the order set out in TIMELINE.md: older generations first, '
        'then deeds, then the myths and places that belong to them. Node size shows importance: links, mentions in the notes, '
        'and role in the phase. At the whole-axis view only major names carry a label; zoom in for more names. '
        'Drag to pan, use the wheel or the zoom slider to zoom, and select any node to open it.</p></div></div>'
        '<div class="view-controls" style="margin-bottom:10px">'
        '<div class="chips" id="axisTypes" role="group" aria-label="Show or hide entry types"></div>'
        '<span class="small muted" id="axisStat" style="margin-left:auto" aria-live="polite"></span>'
        '</div>'
        '<div class="view-controls" style="margin-bottom:10px">'
        '<div class="zoom-group" role="group" aria-label="Axis zoom">'
        '<button type="button" class="icon-btn" id="axisZoomOut" aria-label="Zoom out">&minus;</button>'
        '<input type="range" id="axisZoom" min="10" max="480" value="100" step="1" style="width:130px;min-height:44px;accent-color:#e4b65b" aria-label="Zoom level, percent of one-phase fit">'
        '<span class="zoom-level" id="axisZoomLabel">100%</span>'
        '<button type="button" class="icon-btn" id="axisZoomIn" aria-label="Zoom in">+</button>'
        '<button type="button" class="btn small" id="axisFitPhase">Fit current phase</button>'
        '<button type="button" class="btn small ghost" id="axisFitAll">Fit all six phases</button>'
        '</div></div>'
        '<div class="axis-wrap"><canvas id="axis" tabindex="0" role="application" aria-label="Timeline axis: entries drawn in mythic time from left to right and in six type rows. Drag or use arrow keys to pan, plus and minus to zoom, brackets to jump between phases, Enter opens the entry nearest the centre of the view."></canvas></div>'
        '<div class="rail" id="axisRail" aria-label="Jump to a phase"></div>'
        '<div class="axis-legend">'
        '<span><i class="shape t-god"></i> God / goddess</span><span><i class="shape t-hero"></i> Hero / mortal</span>'
        '<span><i class="shape t-monster"></i> Monster</span><span><i class="shape t-place"></i> Place</span>'
        '<span><i class="shape t-myth"></i> Myth / event</span><span><i class="shape t-group"></i> Group</span>'
        '<span class="small" style="margin-left:auto">Node size shows importance. Coloured lines appear when a node is open: gold family, rose conflict, sea-green help and trickery, blue myth and place, silver groups.</span>'
        '</div>'
        '</section>'
    )


def tl_list_view():
    return (
        '<section class="view" id="view-list" role="tabpanel" aria-labelledby="tab-list">'
        '<div class="view-head"><div><h2>Every entry, in mythic order</h2>'
        '<p>The same order as the axis, written out as cards. Search by name or by any word in the notes, '
        'or narrow the list by phase and type. Select a card to read the full entry. Sort by mythic order or by importance. '
        'The Study notes button shows or hides the notes under each card and in entry panels.</p></div></div>'
        '<div class="list-tools">'
        '<div class="search-wrap" style="max-width:360px;flex:1 1 260px"><label class="sr-only" for="listQ">Filter the list</label>'
        '<input id="listQ" type="search" placeholder="Filter by name or word&hellip;" autocomplete="off">'
        '<button type="button" class="clear" id="listQClear" aria-label="Clear list filter">&times;</button></div>'
        '<label class="sr-only" for="listPhase">Phase</label><select class="ctl" id="listPhase"></select>'
        '<label class="sr-only" for="listType">Type</label><select class="ctl" id="listType"></select>'
        '<label class="sr-only" for="listSort">Sort order</label><select class="ctl" id="listSort" aria-label="Sort the list"><option value="mythic">Mythic order</option><option value="importance">Importance order</option></select>'
        '<span class="small muted" id="listStat" aria-live="polite" style="margin-left:auto"></span>'
        '</div>'
        '<div class="entry-list" id="entryList"></div>'
        '<div class="load-more"><button type="button" class="btn" id="listMore" hidden>Show more</button></div>'
        '</section>'
    )


def tl_phases_view():
    return (
        '<section class="view" id="view-phases" role="tabpanel" aria-labelledby="tab-phases">'
        '<div class="view-head"><div><h2>Six phases of mythic time</h2>'
        '<p>The notes do not give dates, so the myth web orders stories by their place in the story of the gods and heroes. '
        'Each phase is a band on the axis. Select a phase to open it there, or pick one of its most connected names.</p></div></div>'
        '<div class="phase-grid" id="phaseGrid"></div>'
        '</section>'
    )


def tl_genealogy_view():
    return (
        '<section class="view" id="view-genealogy" role="tabpanel" aria-labelledby="tab-genealogy">'
        '<div class="view-head"><div><h2>Genealogy: houses and descendants</h2>'
        '<p>Family trees built only from the parent links in the notes. Choose a house on the left. Each tree starts at the '
        'earliest ancestor in the notes who has no recorded parent and follows every parent-to-child link downward. '
        'Spouses, consorts, and other links are in each entry\'s panel.</p></div></div>'
        '<div class="gen-layout">'
        '<aside class="panel house-list" aria-label="Houses">'
        '<label class="sr-only" for="houseQ">Find a house</label>'
        '<input id="houseQ" type="search" placeholder="Find a house&hellip;" autocomplete="off">'
        '<div id="houseList"></div></aside>'
        '<div class="panel tree-wrap" id="treeWrap"></div>'
        '</div></section>'
    )


def tl_groups_view():
    return (
        '<section class="view" id="view-groups" role="tabpanel" aria-labelledby="tab-groups">'
        '<div class="view-head"><div><h2>Groups and companies</h2>'
        '<p>The named groups in the notes: Olympians, Titans, Muses, Nymphs, Argonauts, and more. '
        'Members come from the member links and the group tags stored on each entry.</p></div></div>'
        '<h3 class="subhead">Named groups</h3>'
        '<div class="card-grid" id="groupEntries"></div>'
        '<h3 class="subhead">Group tags</h3>'
        '<p class="subpara">Tags group entries that share a place, a people, or a family in the notes. Tags with three or more entries are listed.</p>'
        '<div class="card-grid" id="groupTags"></div>'
        '</section>'
    )


def tl_types_view():
    return (
        '<section class="view" id="view-types" role="tabpanel" aria-labelledby="tab-types">'
        '<div class="view-head"><div><h2>Entry types at a glance</h2>'
        '<p>Six types make up the myth web. Each card shows how many entries the type has, how they spread over the phases, '
        'and the most connected names. Select a name to open it.</p></div></div>'
        '<div class="type-grid" id="typeGrid"></div>'
        '</section>'
    )


def tl_connections_view():
    return (
        '<section class="view" id="view-connections" role="tabpanel" aria-labelledby="tab-connections">'
        '<div class="view-head"><div><h2>Connections: every link by relation</h2>'
        '<p>All links in the myth web, sorted by relation. Pick a relation on the left, then filter by name. '
        'Read each row from left to right: the first name, the relation, then the second name. '
        'Select a name to open it; the panel then shows only that name\'s links in the chosen relation.</p></div></div>'
        '<div class="conn-layout">'
        '<aside class="panel rel-pick" id="relPick" aria-label="Relation types"></aside>'
        '<div>'
        '<div class="panel" style="padding:12px 14px;margin-bottom:12px"><span class="tag-label">Most connected entries</span>'
        '<div class="hub-list" id="hubList" style="margin-top:6px"></div></div>'
        '<div class="panel conn-list">'
        '<div style="display:flex;flex-wrap:wrap;gap:8px 12px;align-items:baseline;margin-bottom:4px">'
        '<h3 id="connTitle" style="font-family:var(--f-display);font-size:26px;margin:0;font-weight:600"></h3>'
        '<span class="small muted" id="connStat" style="margin-left:auto" aria-live="polite"></span></div>'
        '<p class="small muted" id="connDesc" style="margin:0 0 10px"></p>'
        '<div class="search-wrap" style="max-width:360px;margin-bottom:10px"><label class="sr-only" for="connQ">Filter links by name</label>'
        '<input id="connQ" type="search" placeholder="Filter links by name&hellip;" autocomplete="off"></div>'
        '<div id="connRows"></div>'
        '<div class="load-more"><button type="button" class="btn" id="connMore" hidden>Show more</button></div>'
        '</div></div></div></section>'
    )


def main():
    final, links = load_data()
    myths = json.loads((ROOT / "myths.json").read_text(encoding="utf-8"))
    meta, stats = final["meta"], links["stats"]
    n_entries = len(final["entries"])
    n_links = stats["totalLinks"]
    n_linked = stats["entriesWithLinks"]
    n_sources = len(meta["sources"])
    n_myths = myths["meta"]["count"]
    n_cycles = len(myths["meta"]["cycles"])
    n_sections = myths["meta"]["sections"]

    stat_strip = (
        '<div class="stat-strip" aria-label="Collection totals">'
        f'<span class="stat"><b>{n_myths}</b> myths</span>'
        f'<span class="stat"><b>{n_cycles}</b> cycles</span>'
        f'<span class="stat"><b>{n_sections}</b> story sections</span>'
        f'<span class="stat"><b>{n_entries:,}</b> entries</span>'
        f'<span class="stat"><b>{n_links:,}</b> links</span>'
        f'<span class="stat"><b>{n_sources}</b> sources</span>'
        '</div>'
    )

    lib_view = (
        '<section class="view-lib" id="viewLibrary" aria-label="Myth library">'
        '<section class="toolbar panel lib-controls" aria-label="Search and filters">'
        '<div class="toolbar-row">'
        '<div class="search-wrap"><label class="sr-only" for="libQ">Search myths and figures by Greek or Roman name</label>'
        '<input id="libQ" type="search" autocomplete="off" spellcheck="false" placeholder="Search myths, figures, places by Greek or Roman name&hellip;" role="combobox" aria-expanded="false" aria-controls="libSuggest">'
        '<button type="button" class="clear" id="libQClear" aria-label="Clear search">&times;</button>'
        '<div class="suggest" id="libSuggest" role="listbox" hidden></div></div>'
        '<button type="button" class="btn small ghost" id="libReset" title="Show every myth, cycle, figure, place and source">Reset filters</button>'
        '<span class="small muted" id="libCount" aria-live="polite" style="margin-left:auto"></span>'
        '</div>'
        '<div class="toolbar-row"><span class="tag-label">Cycle</span><div class="chips" id="libCycleChips" role="group" aria-label="Cycles of myths"></div></div>'
        '<div class="toolbar-row">'
        '<label class="sr-only" for="libFig">Filter by figure</label>'
        '<select class="ctl" id="libFig" aria-label="Filter by figure"><option value="all">All figures</option></select>'
        '<label class="sr-only" for="libPlace">Filter by place</label>'
        '<select class="ctl" id="libPlace" aria-label="Filter by place"><option value="all">All places</option></select>'
        '<label class="sr-only" for="libSource">Filter by source</label>'
        '<select class="ctl" id="libSource" aria-label="Filter by source"><option value="all">All sources</option></select>'
        '</div>'
        '</section>'
        '<div id="libResults" class="lib-results"></div>'
        '</section>'
    )

    myth_view = '<section class="view-myth" id="viewMyth" hidden aria-label="Myth reader"></section>'
    figure_view = '<section class="view-figure" id="viewFigure" hidden aria-label="Figure page"></section>'

    web_welcome = (
        '<div class="empty-detail" id="detailHome">'
        '<div class="badges"><span class="badge phase">Support view: the cast web</span></div>'
        '<h2>The cast as a web</h2>'
        '<p>This is the old constellation map, kept as a support view. The <b>library of myths is home</b>: '
        'read a myth first, then open its cast here. Each node is one entry from the notes: gods, heroes, '
        'monsters, places, myths and groups. The map runs <b>left to right in mythic order</b> and puts each '
        'type in its own lane.</p>'
        '<p><b>Focused on a cast.</b> When you come here from a myth or a figure, only that cast is shown. '
        'Use <b>Widen to all entries</b> above the map to see everything. <b>Reset filters</b> clears the type, '
        'phase, group and link filters.</p>'
        '<p><b>Two views of the full web.</b> <b>By type</b> groups the entries into labelled zones, one for '
        'each type. <b>Story order</b> lays the entries out in the order they first appear across the myths, '
        'with one station per myth in library order. The choice is saved in this browser.</p>'
        '<p><b>2D and 3D.</b> Switch between flat and 3D. In 3D the nodes fill x, y and z: By type is '
        'six terraced blocks, and Story order is rows of station blocks that step back and rise. '
        'Drag to pan, Shift+drag or right-drag to orbit, and use the wheel or pinch to zoom.</p>'
        '<p><b>Selection.</b> Select an entry to show only its own name and the names of its direct '
        'connections. Clear the selection to bring back the usual major names.</p>'
        '<p><b>Pin trail.</b> Open an entry and choose <b>Pin to trail</b>, or press <b>P</b>. Pins get numbers; '
        'gold lines join pins that share a link. The trail stays when filters change and when you switch 2D or 3D.</p>'
        '<p><b>Study notes.</b> The <b>Study notes</b> button in the top bar shows or hides the notes from the '
        'sources on every page. The choice is saved in this browser.</p>'
        '<p class="small">Keyboard: Tab to the map; arrows pan; <b>+</b> and <b>&minus;</b> zoom; <b>0</b> fits the '
        'whole map; <b>Enter</b> opens the entry nearest the centre; <b>P</b> pins the selected entry; <b>Esc</b> '
        'closes details.</p>'
        '</div>'
    )

    toolbar = (
        '<section class="toolbar panel" aria-label="Map filters and view controls">'
        '<div class="toolbar-row">'
        '<div class="search-wrap"><label class="sr-only" for="q">Search entries</label>'
        '<input id="q" type="search" autocomplete="off" spellcheck="false" placeholder="Search gods, heroes, monsters, places, myths&hellip;" role="combobox" aria-expanded="false" aria-controls="suggest">'
        '<button type="button" class="clear" id="qClear" aria-label="Clear search">&times;</button>'
        '<div class="suggest" id="suggest" role="listbox" hidden></div></div>'
        '<label class="sr-only" for="phaseSel">Phase of mythic time</label>'
        '<select class="ctl" id="phaseSel" aria-label="Filter by phase of mythic time"></select>'
        '<label class="sr-only" for="groupSel">Group</label>'
        '<select class="ctl" id="groupSel" aria-label="Filter by group"></select>'
        '<div class="mode-switch" role="group" aria-label="View mode">'
        '<button type="button" id="mode2d" aria-pressed="true" title="Flat map: time left to right, type lanes top to bottom">2D Flat</button>'
        '<button type="button" id="mode3d" aria-pressed="false" title="3D lanes: orbit and tilt the map">3D Lanes</button>'
        '</div>'
        '<div class="zoom-group" role="group" aria-label="Map zoom and view">'
        '<button type="button" class="icon-btn" id="zoomOut" aria-label="Zoom out">&minus;</button>'
        '<span class="zoom-level" id="zoomLevel" aria-live="off">100%</span>'
        '<button type="button" class="icon-btn" id="zoomIn" aria-label="Zoom in">+</button>'
        '<button type="button" class="btn small" id="fitBtn" title="Fit the whole map (0)">Fit all</button>'
        '<span class="cam-group only-3d" role="group" aria-label="3D camera">'
        '<button type="button" class="icon-btn" id="orbitL" title="Orbit left ([)" aria-label="Orbit camera left">&#8634;</button>'
        '<button type="button" class="icon-btn" id="orbitR" title="Orbit right (])" aria-label="Orbit camera right">&#8635;</button>'
        '<button type="button" class="icon-btn" id="tiltU" title="Tilt up" aria-label="Tilt camera up">&#9650;</button>'
        '<button type="button" class="icon-btn" id="tiltD" title="Tilt down" aria-label="Tilt camera down">&#9660;</button>'
        '<button type="button" class="btn small" id="resetCam" title="Reset the 3D view (R)">Reset view</button>'
        '</span>'
        '<button type="button" class="btn small ghost" id="printBtn" title="Print a readable list of the entries in view">Print list</button>'
        '</div></div>'
        '<div class="toolbar-row"><span class="tag-label">Type</span><div class="chips" id="typeChips" role="group" aria-label="Entry types"></div>'
        '<button type="button" class="btn small ghost" id="resetFilters" title="Show every entry, phase, group and link family">Reset filters</button></div>'
        '<div class="toolbar-row"><span class="tag-label">Links</span><div class="chips" id="famChips" role="group" aria-label="Link families"></div>'
        '<span class="small muted" id="statVis" style="margin-left:auto" aria-live="polite"></span></div>'
        '</section>'
    )

    trail_panel = (
        '<section class="trail-panel panel" id="trailPanel" aria-label="Pin trail">'
        '<div class="trail-head">'
        '<button type="button" class="trail-toggle" id="trailToggle" aria-expanded="false" aria-controls="trailBody">&#9733; Pin trail <span id="trailCount">(0)</span></button>'
        '<span class="small muted" id="trailHint">Pin entries as you explore. Gold lines join pins that share a link; the dashed line follows pin order.</span>'
        '<button type="button" class="btn small" id="trailClear" hidden>Clear trail</button>'
        '</div>'
        '<div id="trailBody" hidden>'
        '<div class="trail-name-row"><label for="trailName">Trail name</label>'
        '<input id="trailName" type="text" maxlength="80" placeholder="Name this trail, for example: House of Atreus"></div>'
        '<ol id="trailList"></ol>'
        '</div>'
        '</section>'
    )

    list_panel = (
        '<details class="panel list-wrap" id="listWrap" style="padding:10px 14px;margin:0 0 14px">'
        '<summary style="cursor:pointer;min-height:36px;display:inline-flex;align-items:center;color:var(--gold-hi);font-weight:600;gap:8px">Read the filtered entries as a list</summary>'
        '<p class="small muted" id="listNote" style="margin:8px 0 6px"></p>'
        '<div class="entry-list" id="visList"></div>'
        '</details>'
    )

    stage = (
        '<div class="explorer">'
        '<div class="stage-wrap" id="stageWrap">'
        '<canvas id="stage" tabindex="0" role="application" aria-label="2D constellation map of mythology entries. Drag or use arrow keys to pan, plus and minus to zoom, 0 to fit, Enter opens the entry nearest the centre of the view."></canvas>'
        '<canvas id="gl" tabindex="0" role="application" aria-label="3D constellation map of mythology entries. Drag to pan, Shift and drag to orbit, wheel or pinch to zoom, Enter opens the entry nearest the centre of the view." aria-hidden="true"></canvas>'
        '<canvas id="glOverlay" aria-hidden="true"></canvas>'
        '<div class="stage-hint" aria-hidden="true"><span class="only-2d">Drag to pan &middot; wheel or pinch to zoom &middot; click a node for details</span><span class="only-3d">Drag to pan &middot; Shift+drag or right-drag to orbit &middot; wheel or pinch to zoom &middot; click a node for details</span></div>'
        '<div class="stage-empty" id="stageEmpty" hidden><div><b>No entries match these filters</b>Turn a type or link family back on, or press Reset filters.</div></div>'
        '</div>'
        '<aside class="detail panel" id="detail" aria-label="Entry details" tabindex="-1">' + web_welcome + '</aside>'
        '</div>'
        '<div id="backdrop" class="drawer-backdrop" hidden></div>'
    )

    web_view = (
        '<section class="view-web" id="viewWeb" hidden aria-label="Cast web, the support view">'
        '<div class="web-bar panel">'
        '<a class="btn small" href="#lib">&larr; Myth library</a>'
        '<span class="small muted web-bar-note">The cast web is a support view. Open a myth, then use <b>See the cast as a web</b>.</span>'
        '<div class="mode-switch arrange-switch" id="arrangeSwitch" role="group" aria-label="Web layout">'
        '<button type="button" id="arrangeType" aria-pressed="true" title="Organized by type: gods, heroes, other types, places, myths and groups each in their own labelled zone">By type</button>'
        '<button type="button" id="arrangeStory" aria-pressed="false" title="Story order: entries in the order they first appear across the myths, in library order">Story order</button>'
        '</div>'
        '<span id="focusBar" class="focus-bar" hidden><b>Focused on: <span id="focusLabel"></span></b>'
        '<button type="button" class="btn small" id="focusWiden">Widen to all entries</button></span>'
        '</div>'
        + toolbar + trail_panel + list_panel + stage + '</section>'
    )

    tl_view = (
        '<section class="view-tl" id="viewTimeline" hidden aria-label="Timeline, genealogy and connections">'
        '<div class="view-head tl-head"><div>'
        '<div class="eyebrow">Timeline and genealogy</div>'
        '<h2>Mythology in <em>Mythic Time</em></h2>'
        '<p>Seven ways to read the same collection: an axis of mythic time, a full list, the six phases, family trees, groups, types, '
        'and every connection. Node size and labels follow importance. Select any name to read its entry and sources, or print '
        'the current view as a readable list.</p></div></div>'
        '<div class="tabs-wrap tl-tabs"><div class="tabs-line"><div class="tabs" role="tablist" aria-label="Timeline views">' + tl_tabs_html() + '</div>'
        '<button type="button" class="btn small print-view-btn" id="printViewBtn" title="Print a readable list of the entries in this view, not a picture">Print this view</button></div></div>'
        + tl_axis_view() + tl_list_view() + tl_phases_view() + tl_genealogy_view() + tl_groups_view()
        + tl_types_view() + tl_connections_view() +
        '<aside class="detail drawer-panel" id="tlDrawer" aria-label="Entry details" aria-hidden="true" tabindex="-1"></aside>'
        '<div id="tlBackdrop" class="tl-backdrop" hidden></div>'
        '<div id="tlTip" class="tip" role="tooltip" hidden></div>'
        '</section>'
    )

    footer = (
        '<footer style="max-width:1500px;margin:0 auto;padding:8px 20px 34px;color:var(--faint);font-size:13px">'
        '<div class="meander" style="opacity:.35;margin-bottom:12px" aria-hidden="true"></div>'
        'Built from <b>Morford and Lenardon, Classical Mythology (7th ed.)</b> and the Mythology study notes: ' + esc(', '.join(s["short"] for s in meta["sources"] if s["key"] != "book")) + '. '
        'Every entry and myth page names the book chapter and page for the detail taken from it. '
        'This page is one self-contained file and makes no network requests. '
        f'{n_myths} myths in {n_cycles} cycles, {n_entries:,} entries, {n_links:,} links. '
        'The timeline, genealogy and connection views are part of this page: <a href="#timeline">open the timeline views &rarr;</a>'
        '</footer>'
    )

    html = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="color-scheme" content="dark">\n'
        '<title>the myth web &mdash; gods, heroes and myths, linked</title>\n'
        '<meta name="description" content="the myth web: gods, heroes and myths, linked. '
        f'{n_myths} myth retellings in {n_cycles} cycles, {n_entries:,} entries and a cast web, built from study notes.">\n'
        '<style>\n' + asset("style.css") + '\n' + asset("library.css") + '</style>\n</head>\n<body>\n'
        '<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="top"><div class="top-inner">'
        '<div class="brand"><div class="eyebrow">gods, heroes and myths, linked</div>'
        '<h1>the myth <em>web</em></h1>'
        '<p class="sub">Read the myths first. The stories sit in cycles; every figure, place and term in a story '
        'opens its own page. The cast web and the timeline views live in this same page.</p></div>'
        '<nav class="top-nav" aria-label="Views">'
        '<a class="btn" id="navLib" href="#lib">Myths</a>'
        '<a class="btn" id="navWeb" href="#web">Cast web</a>'
        '<a class="btn" id="navTl" href="#timeline">Timeline</a>'
        '<button type="button" class="btn small notes-toggle" id="notesToggle" aria-pressed="true" title="Show or hide study notes">Study notes</button>'
        '</nav>'
        '</div>' + stat_strip + '<div class="meander" aria-hidden="true"></div></header>\n'
        '<main class="web-main" id="main">' + lib_view + myth_view + figure_view + web_view + tl_view + '</main>\n'
        '<section id="printBlock" class="print-only" aria-hidden="true"></section>\n'
        + footer + '\n'
        '<div id="tip" class="tip" role="tooltip" hidden></div>\n'
        + data_script(final, links, myths) +
        '<script>\n' + asset("common.js") + '</script>\n'
        '<script>\n' + asset("web.js") + '</script>\n'
        '<script>\n' + asset("library.js") + '</script>\n'
        '<script>\n' + asset("timeline.js") + '</script>\n'
        '</body>\n</html>\n'
    )
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT.name}: {OUT.stat().st_size/1024:.0f} KB, {n_myths} myths in {n_cycles} cycles, "
          f"{n_entries} entries, {n_links} links")


if __name__ == "__main__":
    main()
