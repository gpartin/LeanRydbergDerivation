"""Build the pinned Lean project and audit the stage declarations."""

import re
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    options = sys.argv[1:]
    subprocess.run(["lake", *options, "build"], cwd=root, check=True)
    report = subprocess.check_output(
        ["lake", *options, "env", "lean", "-DwarningAsError=true", "Audit.lean"],
        cwd=root, encoding="utf-8",
    )
    axioms = re.findall(r"depends on axioms: \[([^\]]*)\]", report)
    checked = len(axioms) + report.count("does not depend on any axioms")
    if checked != 24:
        raise SystemExit(f"Expected 24 reports, found {checked}")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    for use in axioms:
        unexpected = {item.strip() for item in use.split(",")} - allowed
        if unexpected:
            raise SystemExit(f"Unexpected axioms: {sorted(unexpected)}")
    print(report, end="")


if __name__ == "__main__":
    main()
