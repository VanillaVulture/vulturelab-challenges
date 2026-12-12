# Contributing

Try a case and report confusing objectives, damaged downloads, tool compatibility
issues, or missing documentation. Keep answers and recovered evidence out of public
issues. Mark any unavoidable solution discussion clearly as a spoiler.

## Add a case

1. Copy the outline in `templates/CHALLENGE.md` into a new numbered folder under
   `challenges/`.
2. Create synthetic evidence and give the learner a self-contained objective.
3. Include `README.md`, `CASE_NOTES.txt`, `SUBMISSION_TEMPLATE.md`, `HINTS.md`,
   `SHA256SUMS.txt`, and `challenge.json`.
4. Record every supplied evidence file and its hash in both manifests. Use paths
   relative to the case folder, beginning with `evidence/`.
5. Test the entire case from a fresh learner copy. Keep grading keys and generators
   that expose answers outside the learner repository.
6. Add the case to the root catalog and run the checks below.

`challenge.json` uses this structure. Replace placeholder values with real values;
the hash must be the complete SHA-256 of the exact evidence bytes.

```json
{
  "id": "002",
  "title": "Case title",
  "version": "1.0.0",
  "level": 1,
  "estimated_minutes": [20, 40],
  "focus": ["Topic"],
  "archive_name": "VultureLab_002_Case_Title.zip",
  "archive_root": "VultureLab_002",
  "evidence": [{"path": "evidence/example.bin", "sha256": "REPLACE_WITH_64_HEX_DIGITS"}]
}
```

## Run checks

```shell
python tools/verify_evidence.py
python tools/build_packs.py
python tools/build_packs.py --check
python -m unittest discover -s tests -v
```

`build_packs.py` includes only the required learner documents, the case manifest,
and the evidence explicitly listed in that manifest. It refuses to package changed
evidence. It uses fixed ZIP metadata and stored entries so output is independent
of compression-library versions.

When changing an already published case, increment its version, update both hash
manifests if evidence changed, and explain the effect on existing attempts in the
changelog. Run `build_packs.py` after any included document changes as well.

Use synthetic data throughout. Keep the tone practical and problem-first, and avoid
putting a solution into the scenario, filenames, hint titles, or public test assertions.
