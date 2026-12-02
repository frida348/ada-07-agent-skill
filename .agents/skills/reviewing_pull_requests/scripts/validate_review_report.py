"""Validate the structural contract of a draft PR review."""
import argparse
import re
from pathlib import Path

SEVERITIES = ("MUST FIX", "SHOULD FIX", "OPTIONAL")
REQUIRED = (
    "Review Context",
    "Requirements / Acceptance Criteria Reviewed",
    "Test Evidence",
    *SEVERITIES,
    "Open Questions",
    "Final Review Summary",
)


def validate(text: str) -> list[str]:
    sections: dict[str, list[str]] = {}
    current = None
    errors = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            delimiter, tail = marker.groups()
            if fence is None:
                fence = delimiter
            elif delimiter[0] == fence[0] and len(delimiter) >= len(fence) and not tail.strip():
                fence = None
            continue
        if fence is not None:
            continue
        heading = re.fullmatch(r" {0,3}##\s+(.+?)\s*#*\s*", line)
        if heading:
            current = heading.group(1)
            if current in sections and current in REQUIRED:
                errors.append(f"Duplicate section: {current}")
            sections[current] = []
        elif current is not None:
            sections[current].append(line)

    errors.extend(f"Missing section: {name}" for name in REQUIRED if name not in sections)
    summary = sections.get("Final Review Summary", [])
    decisions = [line for line in summary if re.fullmatch(r"Human decision required:\s*YES\s*", line)]
    if len(decisions) != 1:
        errors.append("Final Review Summary must state 'Human decision required: YES' exactly once.")
    finding_ids = set()
    for severity in SEVERITIES:
        findings = [
            match.group(1)
            for line in sections.get(severity, [])
            if (match := re.fullmatch(r" {0,3}###\s+(RF-\d+)\b.*", line))
        ]
        for finding_id in findings:
            if finding_id in finding_ids:
                errors.append(f"Duplicate finding ID: {finding_id}")
            finding_ids.add(finding_id)
        count_line = re.compile(rf"{severity} count:\s*(\d+)\s*")
        counts = [int(match.group(1)) for line in summary if (match := count_line.fullmatch(line))]
        if counts != [len(findings)]:
            errors.append(f"{severity} count must be stated once and equal {len(findings)}.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        text = args.report.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        print(f"INVALID: {error}")
        return 1
    errors = validate(text)
    if errors:
        print("\n".join(f"INVALID: {error}" for error in errors))
        return 1
    print("VALID: PR readiness review structure is complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
