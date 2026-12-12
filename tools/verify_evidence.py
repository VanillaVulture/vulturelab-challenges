"""Validate learner packs without inspecting or revealing case answers."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LEARNER_DOCS = ("README.md", "CASE_NOTES.txt", "SUBMISSION_TEMPLATE.md", "HINTS.md", "SHA256SUMS.txt")


def confined_path(case_dir: Path, relative: str) -> Path:
    """Resolve portable relative paths while rejecting escapes and symlinks."""
    if not isinstance(relative, str) or not relative or "\\" in relative:
        raise ValueError("Expected a nonempty POSIX relative path")
    pure = PurePosixPath(relative)
    if pure.is_absolute() or any(part in (".", "..") or ":" in part for part in pure.parts):
        raise ValueError(f"Unsafe case path: {relative}")
    candidate = case_dir.joinpath(*pure.parts)
    if candidate.is_symlink() or not candidate.resolve().is_relative_to(case_dir.resolve()):
        raise ValueError(f"Case path escapes its directory: {relative}")
    return candidate


def case_directories(root: Path = ROOT) -> list[Path]:
    cases = sorted(p.parent for p in (root / "challenges").glob("*/challenge.json"))
    if not cases:
        raise ValueError("No challenge manifests found")
    return cases


def validate_case(case_dir: Path) -> dict:
    manifest_path = confined_path(case_dir, "challenge.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not re.fullmatch(r"\d{3}", manifest.get("id", "")):
        raise ValueError("Case id must be three digits")
    if not manifest.get("title") or not re.fullmatch(r"\d+\.\d+\.\d+", manifest.get("version", "")):
        raise ValueError("Case title and semantic version are required")
    for field in ("archive_name", "archive_root"):
        value = manifest.get(field, "")
        if not re.fullmatch(r"[A-Za-z0-9_-]+(?:\.zip)?", value):
            raise ValueError(f"Invalid {field}")
    if not manifest["archive_name"].endswith(".zip"):
        raise ValueError("Archive name must end with .zip")
    for name in LEARNER_DOCS:
        if not confined_path(case_dir, name).is_file():
            raise ValueError(f"Missing learner document: {name}")
    items = manifest.get("evidence", [])
    if not items:
        raise ValueError("Case must list evidence")
    expected = {}
    for item in items:
        relative, digest = item["path"], item["sha256"]
        if not relative.startswith("evidence/") or relative in expected:
            raise ValueError(f"Invalid or repeated evidence path: {relative}")
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"Invalid SHA-256: {relative}")
        path = confined_path(case_dir, relative)
        if not path.is_file():
            raise ValueError(f"Missing evidence: {relative}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Evidence hash mismatch: {relative}")
        expected[relative] = digest
    observed = {p.relative_to(case_dir).as_posix() for p in (case_dir / "evidence").rglob("*") if p.is_file()}
    if observed != set(expected):
        raise ValueError("Evidence directory and manifest disagree")
    sums = {}
    for line in (case_dir / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        digest, relative = line.split("  ", 1)
        if relative in sums:
            raise ValueError("Repeated SHA256SUMS entry")
        sums[relative] = digest
    if sums != expected:
        raise ValueError("SHA256SUMS.txt and challenge.json disagree")
    return manifest


def main() -> int:
    try:
        archive_names = set()
        for case in case_directories():
            manifest = validate_case(case)
            if manifest["archive_name"] in archive_names:
                raise ValueError("Repeated archive name")
            archive_names.add(manifest["archive_name"])
            print(f"OK {manifest['id']}: {len(manifest['evidence'])} original evidence files")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
