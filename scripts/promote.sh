#!/usr/bin/env bash
# Publish a project's blog edition (<slug>/assets/blog/) from 07-scheduled into a blog checkout into a local checkout of the blog.
# Usage: scripts/promote.sh <slug> <blog-checkout-path> [--apply]
# Dry run unless --apply is given. Never commits or pushes.
set -euo pipefail

slug="${1:-}"; blog="${2:-}"; apply="${3:-}"
[ -n "$slug" ] && [ -n "$blog" ] || { echo "usage: $0 <slug> <blog-path> [--apply]" >&2; exit 2; }

root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/07-scheduled/$slug/assets/blog"
[ -d "$src" ] || { echo "no blog assets in 07-scheduled (not approved yet?): $src" >&2; exit 1; }
[ -d "$blog/_editions" ] || { echo "not a blog checkout: $blog" >&2; exit 1; }

date="$(sed -n 's/^date:[[:space:]]*//p' "$src/edition.md" | head -1 | tr -d '"')"
[[ "$date" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || { echo "edition.md needs date: YYYY-MM-DD" >&2; exit 1; }

# every listed item must have a yml file
missing=0
for key in $(awk '/^items:/{f=1;next} f&&/^[[:space:]]+-[[:space:]]/{sub(/^[[:space:]]+-[[:space:]]+/,"");print;next} f{exit}' "$src/edition.md"); do
  [ -f "$src/items/$key.yml" ] || { echo "missing item file: items/$key.yml" >&2; missing=1; }
done
[ "$missing" = 0 ] || exit 1
grep -rn 'TODO' "$src" >/dev/null 2>&1 && echo "warning: TODO markers remain in draft" >&2

dest_ed="$blog/_editions/$date-$slug.md"
dest_data="$blog/_data/editions/$slug"
[ -e "$dest_ed" ] || [ -e "$dest_data" ] && echo "note: destination already exists and will be overwritten" >&2

echo "edition: $dest_ed"
echo "data:    $dest_data/ ($(ls "$src/items" | wc -l) items)"
if [ "$apply" != "--apply" ]; then echo "(dry run; pass --apply to write)"; exit 0; fi

mkdir -p "$dest_data"
cp "$src/edition.md" "$dest_ed"
cp "$src/items/"*.yml "$dest_data/"
echo "done. Review with 'git -C $blog status', commit there. After it merges: git mv 07-scheduled/$slug 08-live/$slug"
