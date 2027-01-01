"""Build the pinned owner project and audit every compiled production declaration."""

import re
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    options = sys.argv[1:]
    package = "LeanRydbergDerivation"
    modules = {package} | {
        ".".join(source.relative_to(root).with_suffix("").parts)
        for source in (root / package).rglob("*.lean")
    }
    subprocess.run(["lake", *options, "build", *sorted(modules)], cwd=root, check=True)
    report = subprocess.check_output(
        ["lake", *options, "env", "lean", "-DwarningAsError=true", "Audit.lean"],
        cwd=root, encoding="utf-8",
    )
    axioms = re.findall(r"depends on axioms: \[([^\]]*)\]", report)
    checked = len(axioms) + report.count("does not depend on any axioms")
    if checked != 34:
        raise SystemExit(f"Expected 34 reports, found {checked}")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    for use in axioms:
        unexpected = {item.strip() for item in use.split(",")} - allowed
        if unexpected:
            raise SystemExit(f"Unexpected axioms: {sorted(unexpected)}")
    audited = {line.split()[-1] for line in report.splitlines() if "AUDITED_MODULE " in line}
    if audited != modules or "C19_RYDBERG_AUDIT_PASS" not in report:
        raise SystemExit(f"Incomplete declaration coverage: {sorted(modules ^ audited)}")
    print(report, end="")


if __name__ == "__main__":
    main()
