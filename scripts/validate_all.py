#!/usr/bin/env python3
"""Master validation gate for UPenn CIS 6280 World Models research repo."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    res = subprocess.run(cmd, cwd=str(ROOT))
    if res.returncode != 0:
        raise SystemExit(res.returncode)


def main() -> int:
    run([sys.executable, "scripts/why_ladder.py", "validate-all", "analysis/why-ladder"])
    run([sys.executable, "scripts/why_ladder.py", "audit", "analysis/why-ladder"])
    run([sys.executable, "scripts/why_ladder.py", "index", "analysis/why-ladder"])
    run([sys.executable, "experiments/run_all.py"])
    # Validate survey taxonomy JSON
    tax = json.loads((ROOT / "analysis" / "survey" / "taxonomy.json").read_text(encoding="utf-8"))
    assert len(tax.get("themes", [])) >= 5, "Expected at least 5 themes in taxonomy.json"
    run([sys.executable, "scripts/build_site.py"])
    manifest = json.loads((ROOT / "site" / "manifest.json").read_text(encoding="utf-8"))
    for rel in manifest:
        assert (ROOT / "site" / rel).exists(), f"Missing built page: {rel}"
    print(f"ALL GATES PASSED: {len(manifest)} site pages verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
