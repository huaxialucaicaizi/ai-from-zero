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
# Empty Mac-only templates; keep in repo but out of user-facing zips.
SKIP_DIR_NAMES = {"real-fix-records"}
# ZIP local-header date; fixed for reproducibility (1980-01-01 00:00:00).
FIXED_DATE_TIME = (1980, 1, 1, 0, 0, 0)


def iter_skill_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name in SKIP_NAMES:
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        files.append(path)
    return files


def assert_single_skill_md(name: str, member_names: list[str]) -> None:
    hits = [n for n in member_names if Path(n).name.lower() == "skill.md"]
    if len(hits) != 1:
        raise SystemExit(
            f"{name}.zip: must contain exactly one SKILL.md (case-insensitive); "
            f"found {len(hits)}: {hits}"
        )
    if hits[0] != f"{name}/SKILL.md":
        raise SystemExit(
            f"{name}.zip: sole SKILL.md must be at {name}/SKILL.md, found {hits[0]}"
        )


def build_zip_bytes(name: str) -> bytes:
    skill_dir = ROOT / name
    if not (skill_dir / "SKILL.md").exists():
        raise SystemExit(f"missing {skill_dir / 'SKILL.md'}")
    # Pre-check source tree (same rule Claude Desktop applies to the zip).
    src_hits = [
        p for p in skill_dir.rglob("*") if p.is_file() and p.name.lower() == "skill.md"
    ]
    if len(src_hits) != 1 or src_hits[0].resolve() != (skill_dir / "SKILL.md").resolve():
        rels = [str(p.relative_to(ROOT)) for p in sorted(src_hits)]
        raise SystemExit(
            f"{skill_dir}: must contain exactly one SKILL.md before zipping; found {rels}"
        )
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
        assert_single_skill_md(name, names)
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


def zip_content_manifest(raw: bytes) -> dict[str, str]:
    """Map archive member path -> sha256 of file bytes (ignores compression)."""
    out: dict[str, str] = {}
    with zipfile.ZipFile(io.BytesIO(raw), "r") as zf:
        for info in sorted(zf.infolist(), key=lambda i: i.filename):
            if info.is_dir():
                continue
            out[info.filename] = file_sha256(zf.read(info.filename))
    return out


def check_up_to_date() -> None:
    """Rebuild and compare unzipped member names + per-file content hashes.

    Do not compare compressed zip bytes: zlib/Python versions can differ.
    """
    failures: list[str] = []
    for name in SKILLS:
        fresh = build_zip_bytes(name)
        committed = DIST / f"{name}.zip"
        if not committed.exists():
            failures.append(f"missing committed {committed.relative_to(ROOT)}")
            continue
        fresh_m = zip_content_manifest(fresh)
        committed_m = zip_content_manifest(committed.read_bytes())
        if fresh_m.keys() != committed_m.keys():
            only_fresh = sorted(set(fresh_m) - set(committed_m))
            only_committed = sorted(set(committed_m) - set(fresh_m))
            failures.append(
                f"{committed.relative_to(ROOT)} member list mismatch "
                f"(only in rebuild: {only_fresh}; only in committed: {only_committed}); "
                f"run: python3 scripts/build_zips.py"
            )
            continue
        bad = [k for k in fresh_m if fresh_m[k] != committed_m[k]]
        if bad:
            failures.append(
                f"{committed.relative_to(ROOT)} content stale for: {bad}; "
                f"run: python3 scripts/build_zips.py"
            )
    if failures:
        print("❌ zip freshness check failed:")
        for line in failures:
            print(f"  - {line}")
        raise SystemExit(1)
    print("✅ dist/*.zip up to date (member names + content hashes)")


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
