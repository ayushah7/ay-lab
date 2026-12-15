#!/usr/bin/env python3
"""
AVD Intent Viewer — shows the amplification factor of AVD.
Counts lines of input (group_vars) vs lines of generated config (intended/configs).

Usage: python3 avd_intent_viewer.py
"""

import os
from pathlib import Path


def count_lines(file_path):
    try:
        with open(file_path, "r") as f:
            return sum(1 for _ in f)
    except (IOError, UnicodeDecodeError):
        return 0


def scan_directory(directory, extensions=None):
    results = []
    directory = Path(directory)
    if not directory.exists():
        return results
    for file_path in sorted(directory.rglob("*")):
        if file_path.is_file():
            if extensions and file_path.suffix not in extensions:
                continue
            lines = count_lines(file_path)
            results.append((str(file_path), lines))
    return results


def main():
    base_dir = Path(os.path.dirname(os.path.abspath(__file__)))

    input_files = scan_directory(base_dir / "group_vars", extensions={".yml", ".yaml"})
    output_files = scan_directory(base_dir / "intended" / "configs", extensions={".cfg"})
    doc_files = scan_directory(base_dir / "documentation", extensions={".md", ".csv"})
    anta_files = scan_directory(base_dir / "anta" / "avd_catalogs", extensions={".json"})

    total_input = sum(lines for _, lines in input_files)
    total_output = sum(lines for _, lines in output_files)
    total_docs = sum(lines for _, lines in doc_files)
    total_anta = sum(lines for _, lines in anta_files)
    total_generated = total_output + total_docs + total_anta

    amplification = total_generated / total_input if total_input > 0 else 0

    report = []
    report.append("# AVD Intent Amplification Report")
    report.append("")
    report.append("## Summary")
    report.append("")
    report.append(f"| Metric | Lines |")
    report.append(f"|--------|-------|")
    report.append(f"| **AVD Input** (group_vars) | {total_input:,} |")
    report.append(f"| **EOS Configs** (intended/configs) | {total_output:,} |")
    report.append(f"| **Documentation** (documentation/) | {total_docs:,} |")
    report.append(f"| **ANTA Catalogs** (anta/avd_catalogs) | {total_anta:,} |")
    report.append(f"| **Total Generated** | {total_generated:,} |")
    report.append(f"| **Amplification Factor** | **{amplification:.1f}x** |")
    report.append("")
    report.append(f"> {total_input:,} lines of AVD input generate {total_generated:,} lines of output — a **{amplification:.1f}x** amplification.")
    report.append("")

    report.append("## AVD Input Files")
    report.append("")
    report.append("| File | Lines |")
    report.append("|------|-------|")
    for file_path, lines in input_files:
        name = os.path.relpath(file_path, base_dir)
        report.append(f"| {name} | {lines:,} |")
    report.append("")

    report.append("## Generated EOS Configs")
    report.append("")
    report.append("| File | Lines |")
    report.append("|------|-------|")
    for file_path, lines in output_files:
        name = os.path.relpath(file_path, base_dir)
        report.append(f"| {name} | {lines:,} |")
    report.append("")

    output = "\n".join(report)
    print(output)

    report_path = base_dir / "avd_intent_report.md"
    with open(report_path, "w") as f:
        f.write(output + "\n")
    print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    main()
