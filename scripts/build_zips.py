#!/usr/bin/env python3
"""Build dist/<skill>.zip for each skill. Zip top level is <name>/SKILL.md.

Archives are deterministic: fixed timestamps and sorted members, so CI --check
matches across machines regardless of file mtimes.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = [
    "ai-sources",
    "ai-for-my-job",
    "prompt-coach",
    "setup-doctor",
    "first-build",
    "skill-maker",
]
DIST = ROOT / "dist"
SKIP_NAMES = {".DS_Store", "Thumbs.db"}
# ZIP local-header date; fixed for reproducibility (1980-01-01 00:00:00).
FIXED_DATE_TIME = (1980, 1, 1, 0, 0, 0)


def iter_skill_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name in SKIP_NAMES:
            continue
        files.append(path)
    return files


def build_zip_bytes(name: str) -> bytes:
    skill_dir = ROOT / name
    if not (skill_dir / "SKILL.md").exists():
        raise SystemExit(f"missing {skill_dir / 'SKILL.md'}")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in iter_skill_files(skill_dir):
            arcname = (Path(name) / path.relative_to(skill_dir)).as_posix()
            data = path.read_bytes()
            info = zipfile.ZipInfo(arcname, date_time=FIXED_DATE_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, data)
    raw = buf.getvalue()
    with zipfile.ZipFile(io.BytesIO(raw), "r") as zf:
        names = zf.namelist()
        if f"{name}/SKILL.md" not in names:
            raise SystemExit(f"{name}.zip: missing {name}/SKILL.md inside zip")
        for n in names:
            if n.startswith("/") or n.startswith("..") or Path(n).parts[0] != name:
                raise SystemExit(f"{name}.zip: unexpected member {n!r}")
    return raw


def build_zip(name: str) -> Path:
    DIST.mkdir(parents=True, exist_ok=True)
    out = DIST / f"{name}.zip"
    out.write_bytes(build_zip_bytes(name))
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size} bytes)")
    return out


def file_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_up_to_date() -> None:
    """Rebuild in memory and compare sha256 to committed dist/*.zip."""
    failures: list[str] = []
    for name in SKILLS:
        fresh = build_zip_bytes(name)
        committed = DIST / f"{name}.zip"
        if not committed.exists():
            failures.append(f"missing committed {committed.relative_to(ROOT)}")
            continue
        if file_sha256(fresh) != file_sha256(committed.read_bytes()):
            failures.append(
                f"{committed.relative_to(ROOT)} is stale; run: python3 scripts/build_zips.py"
            )
    if failures:
        print("❌ zip freshness check failed:")
        for line in failures:
            print(f"  - {line}")
        raise SystemExit(1)
    print("✅ dist/*.zip up to date")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify committed dist/<skill>.zip match a fresh build",
    )
    args = parser.parse_args()
    if args.check:
        check_up_to_date()
        return
    for name in SKILLS:
        build_zip(name)


if __name__ == "__main__":
    main()
