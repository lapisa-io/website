#!/usr/bin/env python3
"""Verify Lapisa website AX/UX invariants before deploy or PR merge."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    # 1. SSOT Markdown mirrors must match HTML sources
    res = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_md_mirrors.py"), "--check"],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if res.returncode != 0:
        print("FAIL: build_md_mirrors.py --check failed:", res.stdout, res.stderr, file=sys.stderr)
        return 1
    print(res.stdout.strip())

    # 2. Agent Skills manifest SHA-256 parity
    index_path = ROOT / ".well-known" / "agent-skills" / "index.json"
    skill_path = ROOT / "skills" / "lapisa" / "SKILL.md"
    idx = json.loads(index_path.read_text(encoding="utf-8"))
    skills = idx.get("skills", [])
    if not skills:
        print("FAIL: .well-known/agent-skills/index.json has empty skills list", file=sys.stderr)
        return 1
    want = skills[0].get("sha256", "")
    got = hashlib.sha256(skill_path.read_bytes()).hexdigest()
    if want != got:
        print(f"FAIL: SKILL.md sha256 mismatch: index={want} actual={got}", file=sys.stderr)
        return 1
    print(f"OK: SKILL.md sha256 matches index.json ({got[:16]}...)")

    # 3. Guard against forbidden/retired copy regressions across public surface
    forbidden = [
        ("openrouter", "Do not expose internal/irrelevant vendor names on customer docs"),
        ("shadow-eval", "Do not expose internal shadow evaluation terminology on customer docs"),
        ("unabridged", "Avoid inaccurate 'unabridged' claims (detail cap is 2,000 chars + truncated bool)"),
        ("ready to merge", "Use 'Dependency changes look safe' per 2026-12-30 product canon"),
    ]
    checked = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(ROOT).parts
        if any(
            part in {"scripts", "docs"} or (part.startswith(".") and part != ".well-known")
            for part in rel_parts
        ):
            continue
        if path.suffix.lower() not in {".html", ".md", ".txt", ".json"}:
            continue
        checked += 1
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for needle, reason in forbidden:
            if needle in text:
                rel = path.relative_to(ROOT)
                print(f"FAIL: forbidden term '{needle}' found in {rel} ({reason})", file=sys.stderr)
                return 1
    print(f"OK: scanned {checked} public surface files with 0 forbidden copy regressions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
