#!/usr/bin/env python3
"""
UE5 WidgetBlueprint Orphan-GUID Log Auditor.

Detects `Variable [...] was deleted but still has a GUID referenced by WidgetBlueprint [...]`
errors emitted by `WidgetBlueprintCompiler` (`ensureAlwaysMsgf`), which trigger synchronous
PDB callstack dumps and multi-second GameThread freezes when widgets load via `LoadSynchronous()`.

Usage:
    python tools/check_wbp_guid_log.py <path/to/game.log> [--json]
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r"Variable \[(?P<var>[^\]]+)\] was deleted but still has a GUID referenced by WidgetBlueprint \[(?P<wbp>[^\]]+)\]"
)


def audit_log(log_path: Path) -> dict:
    by_wbp: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    total = 0
    with log_path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = PATTERN.search(line)
            if m:
                by_wbp[m.group("wbp")][m.group("var")] += 1
                total += 1
    return {
        "file": str(log_path),
        "totalErrors": total,
        "affectedBlueprints": {
            wbp: {
                "uniqueOrphanVariables": len(counter),
                "occurrences": sum(counter.values()),
                "sampleVariables": sorted(counter.keys())[:10],
            }
            for wbp, counter in sorted(by_wbp.items())
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit UE5 logs for WidgetBlueprint orphan GUID errors.")
    parser.add_argument("log_file", type=Path, help="Path to UE5 Saved/Logs/*.log")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if not args.log_file.exists():
        print(f"ERROR: Log file not found: {args.log_file}", file=sys.stderr)
        return 2

    report = audit_log(args.log_file)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"File: {report['file']}")
        print(f"Total Orphan-GUID Errors: {report['totalErrors']}")
        for wbp, info in report["affectedBlueprints"].items():
            print(f"  - {wbp}: {info['uniqueOrphanVariables']} unique vars ({info['occurrences']} total hits)")
            print(f"    sample: {', '.join(info['sampleVariables'])}")

    return 1 if report["totalErrors"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
