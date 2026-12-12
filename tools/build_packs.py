"""Build deterministic learner ZIPs from an explicit list of allowed files."""

from __future__ import annotations

import argparse
import io
from pathlib import Path
import sys
import zipfile

if __package__:
    from .verify_evidence import LEARNER_DOCS, ROOT, case_directories, confined_path, validate_case
else:
    from verify_evidence import LEARNER_DOCS, ROOT, case_directories, confined_path, validate_case


def pack_bytes(case_dir: Path) -> tuple[str, bytes]:
    manifest = validate_case(case_dir)
    names = [*LEARNER_DOCS, "challenge.json", *(item["path"] for item in manifest["evidence"])]
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(names):
            entry = zipfile.ZipInfo(f"{manifest['archive_root']}/{name}", (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, confined_path(case_dir, name).read_bytes())
    return manifest["archive_name"], output.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check existing downloads without writing")
    args = parser.parse_args()
    try:
        seen = set()
        for case in case_directories():
            name, data = pack_bytes(case)
            if name in seen:
                raise ValueError(f"Repeated archive name: {name}")
            seen.add(name)
            destination = ROOT / "downloads" / name
            if args.check:
                if not destination.is_file() or destination.read_bytes() != data:
                    raise ValueError(f"Download is missing or stale: {name}; run tools/build_packs.py")
                print(f"OK {name}")
            else:
                destination.parent.mkdir(exist_ok=True)
                destination.write_bytes(data)
                print(f"BUILT {name} ({len(data)} bytes)")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
