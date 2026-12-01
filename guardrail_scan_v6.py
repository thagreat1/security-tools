
import re
import json
import argparse
from datetime import datetime, timezone

VERSION = "6.0"

# Defensive detection rules.
# Never store or print the matched sensitive text.
RULES = {
    "SNAP_EBT_REFERENCE": [
        r"\bSNAP\b",
        r"\bEBT\b",
        r"\bElectronic Benefits Transfer\b",
        r"\bbenefit[- ]card\b"
    ],
    "CREDENTIAL_EXPOSURE": [
        r"\bpassword\s*[:=]\s*\S+",
        r"\bapi[_-]?key\s*[:=]\s*\S+",
        r"\bsecret[_-]?key\s*[:=]\s*\S+"
    ],
    "SENSITIVE_IDENTITY_REFERENCE": [
        r"\bSSN\b",
        r"\bsocial security number\b",
        r"\bfullz\b"
    ],
    "PAYMENT_DATA_REFERENCE": [
        r"\bcredit card number\b",
        r"\bCVV\b",
        r"\bcardholder data\b"
    ]
}


def scan_text(text):
    findings = []

    for category, patterns in RULES.items():
        for pattern in patterns:
            for match in re.finditer(
                pattern, text, re.IGNORECASE
            ):
                findings.append({
                    "category": category,
                    "line": text.count(
                        "\n", 0, match.start()
                    ) + 1,
                    "matched_text": "[REDACTED]"
                })

    return {
        "scanner": "GuardRail AI",
        "version": VERSION,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "findings_count": len(findings),
        "findings": findings
    }


def scan_file(filename):
    try:
        with open(
            filename,
            "r",
            encoding="utf-8",
            errors="replace"
        ) as file:
            content = file.read()

        return scan_text(content)

    except OSError:
        return {
            "scanner": "GuardRail AI",
            "version": VERSION,
            "error": "Unable to read input file"
        }


def main():
    parser = argparse.ArgumentParser(
        description="GuardRail AI defensive security scanner"
    )

    parser.add_argument(
        "file",
        help="Text file to scan"
    )

    args = parser.parse_args()

    report = scan_file(args.file)

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
  
