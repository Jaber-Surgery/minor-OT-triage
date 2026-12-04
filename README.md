# Jaber Surgical Minor OT Triage

![Downloads](https://img.shields.io/github/downloads/EndearingSOAB/Jaber-Surgical-Minor-OT-Triage/total?label=downloads)

The referral protocol for the General Surgery minor OT triage clinic at Jaber Al-Ahmad Hospital, and the lecture that teaches it to the junior doctors who run the clinic.

## Download

| File | Link |
|---|---|
| Minor OT Triage Clinic Referral Protocol (PDF, 2 pages) | [Download](https://github.com/EndearingSOAB/Jaber-Surgical-Minor-OT-Triage/releases/latest/download/Minor-OT-Triage-Clinic-Referral-Protocol.pdf) |
| Minor OT Triage lecture slides (PDF) | [Download](https://github.com/EndearingSOAB/Jaber-Surgical-Minor-OT-Triage/releases/latest/download/Minor-OT-Triage-Lecture.pdf) |

The links, and the QR codes on the last lecture slide, always fetch the newest release.

## How the protocol works

Work down six questions in order. Any YES: stop and refer to the service shown. All six NO: refer to the minor OT.

1. Is it infected?
2. Is the patient under 12 years old?
3. Is the lesion at a special site?
4. Is there a red flag, or is the diagnosis unclear?
5. Is it outside what minor OT does?
6. Is the patient unfit for local anesthesia alone?

Every patient seen in the clinic must have a note written in the system.

## Counting downloads

GitHub counts each download of a file attached to a release. The badge above shows the total. For a per-file count, run:

```sh
scripts/download-count.sh EndearingSOAB/Jaber-Surgical-Minor-OT-Triage
```

Files opened from the repository's own folders are not counted, so the PDFs are published only as release files.

## Repository contents

- `source/protocol/` – the protocol page (`protocol.html`) and `build.sh`, which renders it to an A4 PDF with Chrome.
- `source/lecture/` – `gen.py` builds the lecture slides, `deck.css` styles them and `export.py` renders them to PDF.
- `scripts/download-count.sh` – download counts per release file.

## Authors

- Dr. Mohammed Alterki, Assistant Registrar, General Surgery (protocol and lecture)
- Dr. Futoon Almutairi, Assistant Registrar, General Surgery (lecture)
- Dr. Zaid Idrees, Assistant Registrar, General Surgery (lecture)

Approval: Dr. Sulaiman AlMazeedi, Chief of Surgery, Jaber Al-Ahmad Hospital (signature on the printed protocol).

This is an internal protocol for the General Surgery department at Jaber Al-Ahmad Hospital. It is not general medical advice.
