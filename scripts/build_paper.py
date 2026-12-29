#!/usr/bin/env python3
"""Build the single self-contained manuscript and check its final LaTeX log."""
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
STEM = "Raymond_Critical_Chaos_CUE_25753049_v1"


def main():
    engine = shutil.which("tectonic")
    if engine is None:
        sys.exit("Tectonic is required. Install it or compile the one TeX entry point with a complete LaTeX distribution.")
    logs = ROOT / "build_logs"
    logs.mkdir(exist_ok=True)
    result = subprocess.run(
        [engine, "-k", "--keep-logs", STEM + ".tex"],
        cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    (logs / f"{STEM}_build.txt").write_text(result.stdout)
    if result.returncode:
        sys.stderr.write(result.stdout)
        sys.exit(result.returncode)
    final_log = (ROOT / (STEM + ".log")).read_text(errors="replace")
    forbidden = (
        "There were undefined references", "There were multiply-defined labels",
        "LaTeX Warning: Citation", "LaTeX Warning: Reference",
        "Overfull ", "Underfull ",
    )
    warnings = [line for line in final_log.splitlines()
                if any(token in line for token in forbidden)]
    if warnings:
        sys.stderr.write("Final build requires attention:\n" + "\n".join(warnings) + "\n")
        sys.exit(1)
    print(f"Built {STEM}.pdf; no unresolved references, duplicate labels or box warnings.")


if __name__ == "__main__":
    main()
