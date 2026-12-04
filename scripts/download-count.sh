#!/bin/sh
# Print how many times each release file has been downloaded, and the total.
# Needs the GitHub CLI (gh), signed in. Usage: scripts/download-count.sh OWNER/REPO
set -e
REPO="${1:?usage: scripts/download-count.sh OWNER/REPO}"

gh api "repos/$REPO/releases" --paginate \
  --jq '.[] | .tag_name as $t | .assets[] | "\($t)\t\(.download_count)\t\(.name)"' |
  awk -F '\t' '
    BEGIN { printf "%-10s %10s  %s\n", "RELEASE", "DOWNLOADS", "FILE" }
    { printf "%-10s %10d  %s\n", $1, $2, $3; total += $2 }
    END { printf "%-10s %10d\n", "TOTAL", total }'
