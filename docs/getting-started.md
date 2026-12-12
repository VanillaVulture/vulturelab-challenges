# Getting started

Download a case ZIP from the repository's main README. Extract the outer download
normally and read the case's `README.md` and `CASE_NOTES.txt` before inspecting evidence.
Keep the original evidence and use working copies for experiments.

## Suggested Windows toolkit

| Tool | Purpose | Official download |
| --- | --- | --- |
| ImHex | Inspect and edit bytes | [Releases](https://github.com/WerWolv/ImHex/releases/latest) |
| 7-Zip | Inspect and extract archives | [7-zip.org](https://www.7-zip.org/) |
| Notepad or an existing code editor | Read briefs, CSV logs, and notes | Already available on most systems |
| An image viewer | Inspect recovered visual evidence | Your operating system's viewer |

For a typical Intel or AMD Windows computer, choose an x86_64/x64 build.
An ARM64 build is for an ARM-based computer. Equivalent tools on Linux or macOS are
fine; none of the case objectives requires one specific program.

Python is optional for learners. It is required only if you want to run the repository
integrity checks or build the downloadable packs yourself.

## Case 002: network evidence

Use [Wireshark](https://www.wireshark.org/download.html) to read the supplied packet
capture as a file. No live capture is needed. An existing installation is sufficient.
The other evidence is plain CSV and can be read in a text editor or spreadsheet.
For analysis help, see the [official Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/).

## Hints and findings

`HINTS.md` contains expandable hints. Read the least specific one first and return to
the evidence before opening another. There is no time limit.

Fill out `SUBMISSION_TEMPLATE.md`, or keep equivalent notes in your own format.
A strong finding names the artifact or event, gives a precise observation, and explains
what that observation supports. Include failed approaches when they help explain a decision.

For peer sessions, arrange submission and debriefing with the person running the case.
There is no hosted grader or public answer submission service.

## Hashes

`SHA256SUMS.txt` records the supplied evidence's original SHA-256 hashes. Changed working
copies will have different hashes. Hash differences indicate changed bytes; they do not
by themselves establish who changed them or why.
