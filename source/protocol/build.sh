#!/bin/sh
# Render protocol.html to an A4 PDF with headless Chrome.
# The page loads its fonts from Google Fonts, so build with internet access.
set -e
cd "$(dirname "$0")"
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=8000 \
  --print-to-pdf="Minor-OT-Triage-Clinic-Referral-Protocol.pdf" "file://$PWD/protocol.html"
echo "Minor-OT-Triage-Clinic-Referral-Protocol.pdf"
