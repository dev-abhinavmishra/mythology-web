"""Build the typed link graph (links.json) from final.json."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from data import REL_LABEL, REL_FAMILY  # noqa: E402

M = ROOT.parents[1]
FINAL = M / "final.json"
OUT = M / "links.json"

SYMMETRIC = {"spouse", "sibling", "consort", "fights", "counterpart"}


def build(entries):
    keys = {e["key"] for e in entries}
    edges = set()

    def add(a, b, rel):
        if a == b or a not in keys or b not in keys:
            return
        if rel in SYMMETRIC and a > b:
            a, b = b, a
        edges.add((a, b, rel))

    for e in entries:
        k = e["key"]
        for p in e.get("parents", []) + e.get("foster_parents", []):
            add(p, k, "parent")
        for c in e.get("children", []):
            add(k, c, "parent")
        for f, rel in (("spouse", "spouse"), ("siblings", "sibling"), ("consorts", "consort"), ("fights", "fights"), ("counterpart", "counterpart")):
            for t in e.get(f, []):
                add(k, t, rel)
        for t in e.get("kills", []):
            add(k, t, "kills")
        if e.get("killed_by"):
            add(e["killed_by"], k, "kills")
        for t in e.get("helps", []):
            add(k, t, "helps")
        for t in e.get("tricks", []):
            add(k, t, "tricks")
        for t in e.get("members", []):
            add(k, t, "member")
        for t in e.get("features", []):
            add(k, t, "features")
        for t in e.get("setting", []):
            add(k, t, "setting")
        for t in e.get("at", []):
            add(k, t, "at")
        for t in e.get("blinds", []):
            add(k, t, "kills")
    # make sure the counterpart link is symmetric
    extra = set()
    for a, b, rel in edges:
        if rel == "counterpart":
            extra.add((b, a, rel))
    edges |= extra
    # drop duplicate links between the same two entries with the same relation;
    # for "features" keep the myth as the source ("Features" / "Appears in").
    etypes = {e["key"]: e["type"] for e in entries}
    final = {}
    for a, b, rel in sorted(edges):
        ta, tb = etypes.get(a), etypes.get(b)
        if rel == "features" and ta != "myth":
            if tb == "myth":
                a, b, ta, tb = b, a, tb, ta          # myth -> character/place
            elif tb == "group" and ta != "group":
                rel = "member"                        # membership stored as "features"
        if rel == "member" and ta != "group" and tb == "group":
            a, b = b, a                               # group -> member
        key = (rel,) + tuple(sorted((a, b)))
        if key not in final:
            final[key] = (a, b, rel)
    return sorted(final.values())


def main():
    data = json.loads(FINAL.read_text(encoding="utf-8"))
    entries = data["entries"]
    edges = build(entries)
    deg = Counter()
    nb = defaultdict(set)
    for a, b, rel in edges:
        deg[a] += 1
        deg[b] += 1
        nb[a].add(b)
        nb[b].add(a)
    by_rel = Counter(rel for _, _, rel in edges)
    zero = [e["key"] for e in entries if deg[e["key"]] == 0]
    by_type = defaultdict(lambda: [0, 0])
    for e in entries:
        by_type[e["type"]][1] += 1
        if deg[e["key"]]:
            by_type[e["type"]][0] += 1
    top = sorted(entries, key=lambda e: -deg[e["key"]])[:12]
    stats = {
        "totalLinks": len(edges),
        "byRelation": {r: by_rel.get(r, 0) for r in REL_LABEL},
        "entriesWithLinks": len(entries) - len(zero),
        "entriesWithoutLinks": len(zero),
        "zeroLinkEntries": zero,
        "averageDegree": round(sum(deg.values()) / max(1, len(entries)), 2),
        "maxDegree": max(deg.values()) if deg else 0,
        "mostConnected": [{"key": e["key"], "title": e["title"], "type": e["type"], "degree": deg[e["key"]]} for e in top],
        "coverageByType": {t: {"withLinks": v[0], "total": v[1]} for t, v in by_type.items()},
        "averageNeighbours": round(sum(len(v) for v in nb.values()) / max(1, len(entries)), 2),
    }
    out = {
        "relations": {r: {"out": REL_LABEL[r][0], "in": REL_LABEL[r][1], "family": REL_FAMILY.get(r, "other")} for r in REL_LABEL},
        "links": [[a, b, rel] for a, b, rel in edges],
        "stats": stats,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("links.json:", stats["totalLinks"], "links;", stats["entriesWithLinks"], "of", len(entries), "entries linked;",
          stats["entriesWithoutLinks"], "without links; avg degree", stats["averageDegree"])
    print("by relation:", stats["byRelation"])
    if zero:
        print("zero-link entries:", zero[:40])


if __name__ == "__main__":
    main()
