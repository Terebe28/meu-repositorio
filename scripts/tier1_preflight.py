#!/usr/bin/env python3
"""Read-only preflight for Tier 1 repository hygiene.

This is a lightweight guardrail, not a complete secret scanner or security audit.
It runs using only the Python standard library and never prints file contents.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "SECURITY.md",
    "security/README.md",
    "security/threat-model.md",
    "security/secret-handling.md",
    "security/identity-and-access.md",
    "security/branch-protection.md",
    "security/incident-response.md",
    "security/backup-and-recovery.md",
    "security/audit-evidence.md",
    "security/agent-tool-boundaries.md",
    "security/data-lifecycle.md",
    "security/change-release-gates.md",
)
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".py", ".txt", ".json", ".toml"}
FORBIDDEN_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}
PATTERNS = (
    re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bsk-[A-Za-z0-9]{24,}\b"),
)
CONFLICT_MARKERS = ("<<<<<<< ", ">>>>>>> ", "=======")


def tracked_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )
    return [
        ROOT / item.decode("utf-8", errors="replace")
        for item in result.stdout.split(b"\0")
        if item
    ]


def main() -> int:
    failures: list[str] = []
    files = tracked_files()

    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            failures.append(f"Missing required Tier 1 document: {relative}")

    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        if path.name in FORBIDDEN_NAMES:
            failures.append(f"Forbidden credential/config filename tracked: {rel}")
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES or not path.is_file():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            failures.append(f"Tracked text file is not valid UTF-8: {rel}")
            continue
        except OSError:
            failures.append(f"Unable to read tracked text file: {rel}")
            continue

        for number, line in enumerate(content.splitlines(), start=1):
            if any(line.lstrip().startswith(marker) for marker in CONFLICT_MARKERS):
                failures.append(f"Possible merge-conflict marker: {rel}:{number}")
                break
            if any(pattern.search(line) for pattern in PATTERNS):
                failures.append(f"Possible secret pattern detected: {rel}:{number}")
                break

    if failures:
        print("TIER 1 PREFLIGHT: FAIL")
        for failure in failures:
            print(f"- {failure}")
        print("No file contents or matched secret values are printed.")
        return 1

    print(f"TIER 1 PREFLIGHT: PASS ({len(files)} tracked files inspected)")
    print("Required documents present; no configured high-confidence patterns found.")
    print("This is not proof that the repository contains no secrets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
