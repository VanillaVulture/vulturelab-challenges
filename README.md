# VultureLab Challenges

Hands-on cybersecurity cases for people who learn by investigating.

Each case gives you a scenario, an objective, and a small evidence pack. Pick your
own tools, investigate independently, and explain your findings with evidence.
Progressive hints are available when you get stuck.

**Start here:** [Download Challenge 001](downloads/VultureLab_001_The_Broken_Handoff.zip?raw=true),
extract it, and read its `README.md`. No account, VM, Python installation, or live
target is needed to attempt this case.

## Challenge catalog

| Case | Level | Focus | Expected time | Start |
| --- | --- | --- | --- | --- |
| 001 - The Broken Handoff | 1 | File forensics and event-log analysis | 20-40 minutes | [Brief](challenges/001-the-broken-handoff/README.md) / [ZIP](downloads/VultureLab_001_The_Broken_Handoff.zip?raw=true) |
| 002 - The Quiet Upload | 2 | Network forensics and timeline reconstruction | 30-50 minutes | [Brief](challenges/002-the-quiet-upload/README.md) / [ZIP](downloads/VultureLab_002_The_Quiet_Upload.zip?raw=true) |

Two cases are available. New cases will be added as they are built and tested.
All supplied systems, accounts, records, and evidence are fictional training material.

## How to practice

1. Download a case and read the brief and case notes.
2. Preserve the original evidence and work on copies.
3. Investigate with any tools or research you like.
4. Reveal hints one at a time only when needed.
5. Record findings in the included submission template. Explain how the evidence
   supports your conclusions, including anything it cannot establish.

For group practice, give everyone the same ZIP and compare approaches after all
participants have had a chance to investigate. Share completed submissions privately
with your facilitator. Public issues are for questions and defects; avoid posting
tokens, recovered files, or complete answers there.

## What's in the project

- Self-contained cases with synthetic evidence and submission templates.
- Optional hints that can be expanded independently.
- SHA-256 manifests to detect changes to the supplied evidence.
- Python tools to verify evidence and reproduce the downloadable ZIPs.
- Automated checks on Windows and Linux.
- A [learning log](docs/learning-log.md) and [portfolio notes](docs/portfolio.md).

See [Getting started](docs/getting-started.md) for tools and
[Contributing](CONTRIBUTING.md) for the case format and checks.

## Maintainer checks

Python 3.11 or newer is needed only for repository maintenance. These tools use the
standard library and do not require third-party packages.

```shell
python tools/verify_evidence.py
python tools/build_packs.py --check
python -m unittest discover -s tests -v
```

The verifier checks file integrity; it does not grade your answers or reveal solutions.
Packaging is deterministic for the checked-in evidence. The tools do not regenerate
the underlying fictional case data.

## Credits and license

Maintained by [Jayden Brady / VanillaVulture](https://github.com/VanillaVulture).
Challenge creation, synthetic evidence, documentation, and tooling were developed
with assistance from OpenAI Codex. The maintainer completed the first case through
guided hands-on practice and reviewed the resulting learning experience.

Distributed under the [MIT License](LICENSE).
