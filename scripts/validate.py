#!/usr/bin/env python3
"""Validate agent-routing metadata. Stdlib only. Exit 1 on any failure."""
import json, re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
errors, warnings = [], []
d = json.loads((root / "index.json").read_text())
areas = {a["id"]: a for a in d.get("areas", [])}
filters = set(d["taxonomy"]["demo_filters"])
html = (root / "demos/index.html").read_text()
card_ids = re.findall(r'<article class="card" id="([^"]+)" data-cat="([^"]+)"', html)
card_map = dict(card_ids)
if len(card_map) != len(card_ids): errors.append("duplicate demo card ids")
all_ids = []
for coll in ("entries", "references", "skills", "demos"):
    for x in d[coll]:
        all_ids.append(x["id"])
        if coll != "demos":
            if x.get("category") not in areas: errors.append(f"{coll}/{x['id']}: category {x.get('category')} not in taxonomy")
            if not x.get("tags"): errors.append(f"{coll}/{x['id']}: no tags")
            if not x.get("use_when"): errors.append(f"{coll}/{x['id']}: no use_when")
            if not x.get("licence"): errors.append(f"{coll}/{x['id']}: no licence")
            if not (root / x["area_file"]).exists(): errors.append(f"{coll}/{x['id']}: area_file missing")
            a = x.get("demo_anchor")
            if a and a.split("#")[-1] not in card_map: errors.append(f"{coll}/{x['id']}: demo_anchor {a} not a card")
for s in d["skills"]:
    for f in ("layer", "install_route", "status"):
        if not s.get(f): errors.append(f"skill/{s['id']}: no {f}")
    if not s.get("url") and not s.get("url_status"): errors.append(f"skill/{s['id']}: no url or url_status")
dup = [i for i in set(all_ids) if all_ids.count(i) > 1]
# demo ids may legitimately equal nothing else; entries/refs/skills must be unique among themselves
non_demo = [x["id"] for c in ("entries","references","skills") for x in d[c]]
dup = [i for i in set(non_demo) if non_demo.count(i) > 1]
if dup: errors.append(f"duplicate ids: {dup}")
demo_ids = {x["id"] for x in d["demos"]}
if demo_ids != set(card_map): errors.append(f"index demos != cards: only-index={demo_ids-set(card_map)} only-cards={set(card_map)-demo_ids}")
for x in d["demos"]:
    if x["demo_filter"] != card_map.get(x["id"]): errors.append(f"demo/{x['id']}: filter mismatch")
    if x["demo_filter"] not in filters: errors.append(f"demo/{x['id']}: filter not in taxonomy")
    for coll, key in (("entries","entry_ids"),("references","reference_ids"),("skills","skill_ids")):
        ids = {y["id"] for y in d[coll]}
        for ref in x[key]:
            if ref not in ids: errors.append(f"demo/{x['id']}: backlink {ref} missing in {coll}")
for a in d["areas"]:
    p = root / a["file"]
    if not p.exists(): errors.append(f"area {a['id']}: file missing"); continue
    fm = p.read_text()[:400]
    for f in ("area:", "use_when:", "demo_filter:", "related_areas:"):
        if f not in fm: errors.append(f"area {a['id']}: frontmatter missing {f}")
    for coll in ("entries","references","skills","demos"):
        actual = sum(1 for x in d[coll] if x.get("category") == a["id"])
        if actual != a["counts"][coll]: errors.append(f"area {a['id']}: {coll} count {a['counts'][coll]} != {actual}")
for k in ("entries","references","skills","demos","areas"):
    if d["counts"][k] != len(d[k]): errors.append(f"counts.{k} {d['counts'][k]} != {len(d[k])}")
# internal links in md/html
for p in list(root.glob("*.md")) + list((root/"categories").glob("*.md")) + list((root/"references").glob("*.md")) + list((root/"docs").glob("*.html")):
    text = p.read_text(errors="ignore")
    for link in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"', text):
        link = link[0] or link[1]
        if link.startswith(("http", "mailto:", "#")) or not link: continue
        path, _, frag = link.partition("#")
        target = (p.parent / path).resolve() if path else p
        if path and not target.exists(): errors.append(f"{p.relative_to(root)}: broken link {link}")
        elif frag and target.suffix == ".html" and f'id="{frag}"' not in target.read_text(errors="ignore"):
            errors.append(f"{p.relative_to(root)}: broken anchor {link}")
for p in root.rglob("*"):
    if p.is_file() and p.suffix in (".md", ".json", ".html", ".txt", ".py") and "screenshots" not in str(p):
        if re.search(r"\bJoshua\b", p.read_text(errors="ignore")):
            errors.append(f"{p.relative_to(root)}: standalone owner name")
print(f"areas={len(areas)} entries={len(d['entries'])} references={len(d['references'])} skills={len(d['skills'])} demos={len(d['demos'])} cards={len(card_map)}")
for w in warnings: print("WARN", w)
if errors:
    print(f"FAIL {len(errors)} errors"); [print(" -", e) for e in errors[:60]]; sys.exit(1)
print("OK all metadata checks pass")
