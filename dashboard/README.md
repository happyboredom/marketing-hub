# Dashboard

A static, self-contained HTML page, regenerated on demand. No server, no dependencies beyond Python 3.

- **Pipeline** — every project as a card in its stage column (the folder is the status), with flags for past-target-launch, idle, and log/folder mismatches.
- **History** — pick a year; months list every logged event (moves, approvals, launches 🚀) and a per-month activity bar. This is the "what did we do, and when" record.

## Build
```
python3 scripts/dashboard.py                              # this hub
python3 scripts/dashboard.py ../acme-hub ../beta-hub      # portfolio across brands
python3 scripts/dashboard.py --hubs-file hubs.txt --json  # list of hub paths + data.json
open dashboard/out/index.html
```
`hubs.txt`: one checkout path per line (relative to the file), `#` comments. Keep your real list outside the template, since it names clients.

## Where the data comes from
Only what each hub already records: stage folders, `PROJECT.md` (name, type, target launch, roles, dated log), `assets/<channel>/` folders, and `brand/brand.md` for the brand name. The history is only as complete as the logs, so projects must log every move as `Moved 03-planning → 04-brief` (see `templates/project/PROJECT.md`). Warnings print when a project has no log or its last logged stage disagrees with its folder.

## Privacy
Output goes to `dashboard/out/` (gitignored) and shows project names across all included hubs. Share it only with people allowed to see every brand in it; for client-facing views build one hub at a time.
