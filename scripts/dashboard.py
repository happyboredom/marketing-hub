#!/usr/bin/env python3
"""Build a self-contained HTML dashboard (pipeline + year/month history) from one or more hub checkouts.

Usage:
  scripts/dashboard.py                      # this repo only
  scripts/dashboard.py ../acme-hub ../beta-hub
  scripts/dashboard.py --hubs-file hubs.txt # one path per line, # comments allowed
  scripts/dashboard.py --json               # also write data.json next to the HTML
Options: -o OUTDIR (default dashboard/out), --stale-days N (default 14)

Reads only: stage folders (NN-name/<slug>/), each project's PROJECT.md, brand/brand.md.
Stdlib only. Never modifies a hub.
"""
import argparse, datetime as dt, json, re, sys
from pathlib import Path

STAGE_RE = re.compile(r"^(\d{2})-(.+)$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MOVE_RE = re.compile(r"(\d{2}-[a-z]+)\s*(?:→|->|to)\s*(\d{2}-[a-z]+)|(?:moved|created)\s+(?:to|in)\s+(\d{2}-[a-z]+)", re.I)


def clean(v):
    v = (v or "").strip()
    return "" if (not v or "|" in v or re.search(r"<[^>]*>|YYYY|^TODO", v)) else v


def field(text, label):
    m = re.search(r"^- \*\*" + label + r":\*\*[ \t]*(.*)$", text, re.M | re.I)
    return clean(m.group(1)) if m else ""


def table_rows(text, heading):
    """Rows (list of cell lists) of the first table after '## heading'."""
    m = re.search(r"^##\s+" + heading + r"\s*$", text, re.M | re.I)
    if not m:
        return []
    rows = []
    for line in text[m.end():].splitlines():
        if line.startswith("## "):
            break
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r"-+", c) for c in cells if c):
                rows.append(cells)
    return rows[1:]  # drop header


def read_hub(path, stale_days, today):
    root = Path(path).resolve()
    if not root.is_dir():
        sys.exit(f"not a directory: {path}")
    brand_md = root / "brand" / "brand.md"
    brand = ""
    if brand_md.exists():
        brand = field(brand_md.read_text(), "Brand")
    brand = brand or root.name
    stages = sorted(
        (p for p in root.iterdir() if p.is_dir() and STAGE_RE.match(p.name)), key=lambda p: p.name
    )
    hub = {"brand": brand, "path": root.name, "stages": [s.name for s in stages], "projects": [], "events": []}
    for st in stages:
        for pd in sorted(p for p in st.iterdir() if p.is_dir() and not p.name.startswith(".")):
            pm = pd / "PROJECT.md"
            warns, text = [], ""
            if pm.exists():
                text = pm.read_text()
            else:
                warns.append("missing PROJECT.md")
            title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), "")
            log = []
            for c in table_rows(text, "Log"):
                if len(c) >= 2 and DATE_RE.match(c[0]):
                    log.append({"date": c[0], "event": c[1], "by": c[2] if len(c) > 2 else ""})
            if pm.exists() and not log:
                warns.append("no dated log entries")
            # consistency: last logged stage should equal the folder
            last_stage = None
            for e in log:
                m = MOVE_RE.search(e["event"])
                if m:
                    last_stage = m.group(2) or m.group(3)
            if last_stage and last_stage != st.name:
                warns.append(f"log says {last_stage}, folder is {st.name}")
            last = max((e["date"] for e in log), default="")
            idle = (today - dt.date.fromisoformat(last)).days if last else None
            target = field(text, "Target launch")
            stage_num = int(STAGE_RE.match(st.name).group(1))
            late = bool(DATE_RE.match(target) and target < today.isoformat() and stage_num < 8)
            roles = {c[0]: c[1] for c in table_rows(text, "Roles") if len(c) >= 2 and clean(c[1])}
            assets = pd / "assets"
            channels = sorted(a.name for a in assets.iterdir() if a.is_dir()) if assets.is_dir() else []
            proj = {
                "slug": pd.name, "name": clean(title) if title != "<Project name>" else pd.name,
                "stage": st.name, "type": field(text, "Type"), "target": target,
                "owner": roles.get("Strategist / owner", ""), "channels": channels,
                "last_update": last, "idle_days": idle,
                "stale": bool(idle is not None and idle > stale_days and stage_num < 8),
                "late": late, "warnings": warns,
            }
            hub["projects"].append(proj)
            for e in log:
                hub["events"].append({**e, "slug": pd.name, "name": proj["name"],
                                      "live": bool(re.search(r"08-live", e["event"]) and MOVE_RE.search(e["event"]))})
    return hub


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("hubs", nargs="*", help="hub checkouts (default: this repo)")
    ap.add_argument("--hubs-file")
    ap.add_argument("-o", "--out", default=None)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--stale-days", type=int, default=14)
    a = ap.parse_args()
    here = Path(__file__).resolve().parent.parent
    hubs = list(a.hubs)
    if a.hubs_file:
        base = Path(a.hubs_file).resolve().parent
        for l in Path(a.hubs_file).read_text().splitlines():
            l = l.split("#")[0].strip()
            if l:
                hubs.append(str((base / l).expanduser()) if not Path(l).expanduser().is_absolute() else str(Path(l).expanduser()))
    hubs = hubs or [str(here)]
    today = dt.date.today()
    data = {"generated": today.isoformat(), "hubs": [read_hub(h, a.stale_days, today) for h in hubs]}
    out = Path(a.out) if a.out else here / "dashboard" / "out"
    out.mkdir(parents=True, exist_ok=True)
    tpl = (here / "dashboard" / "template.html").read_text()
    blob = json.dumps(data).replace("</", "<\\/")
    (out / "index.html").write_text(tpl.replace("/*__DATA__*/null", blob))
    if a.json:
        (out / "data.json").write_text(json.dumps(data, indent=2))
    n = sum(len(h["projects"]) for h in data["hubs"])
    print(f"{out / 'index.html'}: {len(data['hubs'])} hub(s), {n} project(s)")
    for h in data["hubs"]:
        for p in h["projects"]:
            for w in p["warnings"]:
                print(f"warning: {h['brand']}/{p['slug']}: {w}", file=sys.stderr)


if __name__ == "__main__":
    main()
