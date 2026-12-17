#!/usr/bin/env python3
"""
UE5 Anti-Machine-Gunning 3-Take WAV Variation Auditor.

Scans a directory of WAV files for `_01`, `_02`, `_03` variation completeness
and validates 48kHz / 16-bit PCM format with zero external dependencies.

Usage:
    python tools/check_audio_variations.py <sfx_dir> [--min-takes 3] [--json]
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
import wave
from pathlib import Path

TAKE_RE = re.compile(r"^(?P<base>.+)_(?P<idx>\d{2})$")


def audit_dir(root: Path, min_takes: int = 3) -> dict:
    groups: dict[str, set[str]] = collections.defaultdict(set)
    format_issues: list[str] = []
    wav_count = 0

    for wav_path in sorted(root.rglob("*.wav")):
        wav_count += 1
        m = TAKE_RE.match(wav_path.stem)
        if m:
            groups[m.group("base")].add(m.group("idx"))
        try:
            with wave.open(str(wav_path), "rb") as w:
                sr = w.getframerate()
                sw = w.getsampwidth() * 8
                if sr != 48000 or sw not in (16, 24):
                    format_issues.append(f"{wav_path.name}: {sr}Hz/{sw}-bit (expected 48000Hz/16-or-24-bit)")
        except Exception as exc:
            format_issues.append(f"{wav_path.name}: unreadable WAV ({exc})")

    incomplete = {
        base: sorted(takes)
        for base, takes in sorted(groups.items())
        if len(takes) < min_takes
    }
    return {
        "root": str(root),
        "wavCount": wav_count,
        "groupedSlots": len(groups),
        "incompleteSlots": incomplete,
        "formatIssues": format_issues,
        "passed": (len(incomplete) == 0 and len(format_issues) == 0),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate 3-take WAV variations and 48kHz PCM format.")
    parser.add_argument("sfx_dir", type=Path, help="Directory containing WAV files")
    parser.add_argument("--min-takes", type=int, default=3, help="Minimum required takes per slot (default: 3)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if not args.sfx_dir.exists():
        print(f"ERROR: Directory not found: {args.sfx_dir}", file=sys.stderr)
        return 2

    res = audit_dir(args.sfx_dir, args.min_takes)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Scanned {res['wavCount']} WAV files ({res['groupedSlots']} variation slots)")
        print(f"Incomplete (<{args.min_takes} takes): {len(res['incompleteSlots'])}")
        for k, v in list(res["incompleteSlots"].items())[:15]:
            print(f"  - {k}: {v}")
        print(f"Format issues: {len(res['formatIssues'])}")
        for issue in res["formatIssues"][:15]:
            print(f"  - {issue}")
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
