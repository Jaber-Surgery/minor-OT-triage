#!/bin/sh
# One-time publish: creates the public repo inside the jaber-surgery
# organization, pushes the sources,
# and publishes release v1.0 with the two PDFs attached (these are the
# files whose downloads GitHub counts).
#
# Needs: the jaber-surgery organization already created on github.com
#        (github.com/organizations/new; GitHub has no command for this),
#        and the GitHub CLI, signed in:  gh auth login
# Run from the repository folder:    sh scripts/publish.sh
set -e

REPO="jaber-surgery/minor-ot-triage"
PROTOCOL="release/Minor-OT-Triage-Clinic-Referral-Protocol.pdf"
LECTURE="release/Minor-OT-Triage-Lecture.pdf"

for f in "$PROTOCOL" "$LECTURE"; do
  [ -f "$f" ] || { echo "Missing $f. Run this from the repository folder."; exit 1; }
done

gh auth status >/dev/null 2>&1 || { echo "Sign in first: gh auth login"; exit 1; }
gh api "orgs/${REPO%%/*}" >/dev/null 2>&1 || { echo "Create the ${REPO%%/*} organization on github.com first."; exit 1; }

if gh repo view "$REPO" >/dev/null 2>&1; then
  echo "Repo already exists: $REPO"
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$REPO.git"
  git push -u origin main
else
  gh repo create "$REPO" --public \
    --description "Minor OT Triage Clinic Referral Protocol and lecture, General Surgery, Jaber Al-Ahmad Hospital" \
    --source . --remote origin --push
fi

gh release create v1.0 "$PROTOCOL" "$LECTURE" --repo "$REPO" \
  --title "v1.0: Protocol and lecture" \
  --notes "Approved Minor OT Triage Clinic Referral Protocol (2-page PDF) and the accompanying lecture slides (PDF)."

echo
echo "Done. Download links (these are what the QR codes point to):"
echo "  https://github.com/$REPO/releases/latest/download/Minor-OT-Triage-Clinic-Referral-Protocol.pdf"
echo "  https://github.com/$REPO/releases/latest/download/Minor-OT-Triage-Lecture.pdf"
echo "Download count any time:  sh scripts/download-count.sh $REPO"
