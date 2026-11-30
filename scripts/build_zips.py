#!/usr/bin/env python3
"""Build dist/<skill>.zip for each skill. Zip top level is <name>/SKILL.md."""

from __future__ import annotations

import argparse
import hashlib
import sys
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


def iter_skill_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name in SKIP_NAMES:
            continue
        if any(part.startswith(".") and part not in {".", ".."} for part in path.relative_to(skill_dir).parts[:-1]):
            # keep agents/ etc.; skip hidden dirs only
            if any(part.startswith(".") for part in path.relative_to(skill_dir).parts[:-1]):
                pass
        files.append(path)
    return files


def build_zip(name: str) -> Path:
    skill_dir = ROOT / name
    if not (skill_dir / "SKILL.md").exists():
        raise SystemExit(f"missing {skill_dir / 'SKILL.md'}")
    DIST.mkdir(parents=True, exist_ok=True)
    out = DIST / f"{name}.zip"
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in iter_skill_files(skill_dir):
            arcname = Path(name) / path.relative_to(skill_dir)
            zf.write(path, arcname.as_posix())
    # Sanity: top-level entry must be name/SKILL.md
    with zipfile.ZipFile(out, "r") as zf:
        names = zf.namelist()
        if f"{name}/SKILL.md" not in names:
            raise SystemExit(f"{out}: missing {name}/SKILL.md inside zip")
        for n in names:
            if n.startswith("/") or n.startswith("..") or Path(n).parts[0] != name:
                raise SystemExit(f"{out}: unexpected member {n!r}")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size} bytes)")
    return out


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_up_to_date() -> None:
    """Rebuild into a temp dir and compare sha256 to committed dist/*.zip."""
    import tempfile
    import shutil

    failures: list[str] = []
    with tempfile.TemporaryDirectory(prefix="ai-from-zero-zips-") as tmp:
        tmp_root = Path(tmp)
        # temporarily point DIST by building into tmp via rewrite
        for name in SKILLS:
            skill_dir = ROOT / name
            out = tmp_root / f"{name}.zip"
            with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for path in iter_skill_files(skill_dir):
                    arcname = Path(name) / path.relative_to(skill_dir)
                    zf.write(path, arcname.as_posix())
            committed = DIST / f"{name}.zip"
            if not committed.exists():
                failures.append(f"missing committed {committed.relative_to(ROOT)}")
                continue
            if file_sha256(out) != file_sha256(committed):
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
