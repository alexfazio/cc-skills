#!/usr/bin/env python3
"""
Article Style Checker

Checks markdown files for violations of the article writing style guidelines.
Detects:
- Em dashes (—)
- Empty framing phrases
- Other style violations
"""

import re
import sys
from pathlib import Path
from typing import List, Tuple

# Colors for terminal output
RED = '\033[91m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'

# Banned empty framing phrases
FRAMING_PHRASES = [
    r"but here's the reality:",
    r"here's the thing:",
    r"the point:",
    r"at the end of the day:",
    r"the fact of the matter is:",
    r"let me be clear:",
    r"the bottom line is:",
    r"when it comes down to it:",
    r"what it boils down to:",
    r"in reality:",
]

# Em dash variants to check for
EM_DASHES = ['—', '–']  # em dash and en dash

class StyleViolation:
    def __init__(self, line_num: int, line: str, issue: str, suggestion: str = ""):
        self.line_num = line_num
        self.line = line.strip()
        self.issue = issue
        self.suggestion = suggestion

def check_em_dashes(lines: List[str]) -> List[StyleViolation]:
    """Check for em dashes in the text."""
    violations = []
    for i, line in enumerate(lines, 1):
        for dash in EM_DASHES:
            if dash in line:
                suggestion = "Use commas, periods, colons, or parentheses instead"
                violations.append(
                    StyleViolation(i, line, f"Em dash ({dash}) found", suggestion)
                )
                break  # Only report once per line
    return violations

def check_framing_phrases(lines: List[str]) -> List[StyleViolation]:
    """Check for banned empty framing phrases."""
    violations = []
    for i, line in enumerate(lines, 1):
        line_lower = line.lower()
        for phrase in FRAMING_PHRASES:
            if re.search(phrase, line_lower):
                # Extract what comes after the phrase
                match = re.search(phrase + r'\s*(.+)', line_lower)
                if match:
                    actual_point = match.group(1).strip()
                    suggestion = f"State directly: {actual_point}"
                else:
                    suggestion = "State the point directly without the framing phrase"

                violations.append(
                    StyleViolation(
                        i, line,
                        f"Empty framing phrase: '{phrase.replace(r'', '')}'",
                        suggestion
                    )
                )
    return violations

def check_excessive_hedging(lines: List[str]) -> List[StyleViolation]:
    """Check for excessive use of hedging words."""
    hedging_words = [
        r'\bmight\b', r'\bmaybe\b', r'\bperhaps\b', r'\bpossibly\b',
        r'\bprobably\b', r'\bseemingly\b', r'\bapparently\b'
    ]
    violations = []

    for i, line in enumerate(lines, 1):
        # Count hedging words in the line
        hedge_count = sum(1 for word in hedging_words if re.search(word, line.lower()))
        if hedge_count >= 2:
            violations.append(
                StyleViolation(
                    i, line,
                    f"Multiple hedging words ({hedge_count}) in one line",
                    "Be more direct and confident"
                )
            )
    return violations

def check_long_paragraphs(content: str) -> List[StyleViolation]:
    """Check for paragraphs that are too long."""
    violations = []
    paragraphs = content.split('\n\n')
    line_count = 0

    for para in paragraphs:
        para = para.strip()
        if not para or para.startswith('#') or para.startswith('```'):
            line_count += para.count('\n') + 2  # Skip headers and code blocks
            continue

        sentences = [s.strip() for s in re.split(r'[.!?]+', para) if s.strip()]
        if len(sentences) > 6:
            violations.append(
                StyleViolation(
                    line_count + 1, para[:80] + "...",
                    f"Long paragraph ({len(sentences)} sentences)",
                    "Consider breaking into multiple paragraphs (2-5 sentences each)"
                )
            )

        line_count += para.count('\n') + 2

    return violations

def check_file(file_path: Path) -> Tuple[List[StyleViolation], int]:
    """Check a single file for style violations."""
    try:
        content = file_path.read_text(encoding='utf-8')
        lines = content.splitlines()
    except Exception as e:
        print(f"{RED}Error reading {file_path}: {e}{RESET}")
        return [], 0

    violations = []
    violations.extend(check_em_dashes(lines))
    violations.extend(check_framing_phrases(lines))
    violations.extend(check_excessive_hedging(lines))
    violations.extend(check_long_paragraphs(content))

    # Sort by line number
    violations.sort(key=lambda v: v.line_num)

    return violations, len(lines)

def print_report(file_path: Path, violations: List[StyleViolation], total_lines: int):
    """Print a formatted report of style violations."""
    if not violations:
        print(f"{GREEN}✓ {file_path.name}: No style violations found{RESET}")
        return

    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{YELLOW}File: {file_path}{RESET}")
    print(f"{YELLOW}Found {len(violations)} style violation(s){RESET}")
    print(f"{BLUE}{'='*80}{RESET}\n")

    for v in violations:
        print(f"{RED}Line {v.line_num}:{RESET} {v.issue}")
        print(f"  {v.line}")
        if v.suggestion:
            print(f"  {GREEN}→ {v.suggestion}{RESET}")
        print()

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file.md> [file2.md ...]")
        print(f"   or: {sys.argv[0]} <directory>")
        sys.exit(1)

    paths = [Path(arg) for arg in sys.argv[1:]]
    files_to_check = []

    for path in paths:
        if path.is_file() and path.suffix == '.md':
            files_to_check.append(path)
        elif path.is_dir():
            files_to_check.extend(path.rglob('*.md'))
        else:
            print(f"{YELLOW}Warning: Skipping {path} (not a .md file or directory){RESET}")

    if not files_to_check:
        print(f"{RED}No markdown files found to check{RESET}")
        sys.exit(1)

    print(f"{BLUE}Checking {len(files_to_check)} file(s)...{RESET}\n")

    total_violations = 0
    for file_path in files_to_check:
        violations, total_lines = check_file(file_path)
        print_report(file_path, violations, total_lines)
        total_violations += len(violations)

    # Summary
    print(f"\n{BLUE}{'='*80}{RESET}")
    if total_violations == 0:
        print(f"{GREEN}✓ All files passed style checks!{RESET}")
        sys.exit(0)
    else:
        print(f"{YELLOW}Found {total_violations} total violation(s) across {len(files_to_check)} file(s){RESET}")
        sys.exit(1)

if __name__ == '__main__':
    main()
