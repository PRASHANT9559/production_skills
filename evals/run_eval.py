#!/usr/bin/env python3
"""Deterministic repo-hygiene and prescan evaluation harness.

Tests:
1. Repository hygiene: root SKILL.md & YAML frontmatter on line 1, zero broken
   Markdown table pipes, zero broken relative links, zero stale `v2.0`.
2. Secret pre-scan regexes extracted directly from
   `redteam_crash_audit/03_discovery_and_prescan.md` against
   `evals/buggy_demo_app/` (all seeded keys are obviously synthetic).
3. Clearly labels what is NOT covered here (full LLM end-to-end audit recall).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMO = ROOT / "evals" / "buggy_demo_app"
PRESCAN = ROOT / "redteam_crash_audit" / "03_discovery_and_prescan.md"


def extract_fenced_regexes(md_path: Path) -> list[str]:
    text = md_path.read_text(encoding="utf-8")
    m = re.search(r"```regex\n(.*?)\n```", text, re.DOTALL)
    assert m, f"Missing ```regex block in {md_path}"
    return [line.strip() for line in m.group(1).splitlines() if line.strip()]


def check_repo_hygiene() -> list[str]:
    errors: list[str] = []
    if not (ROOT / "SKILL.md").exists():
        errors.append("Missing root SKILL.md")

    all_md = sorted(
        p for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and "evals" not in p.parts
    )
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")

    for p in all_md:
        if "reference" in p.parts:
            continue
        text = p.read_text(encoding="utf-8")
        lines = text.splitlines()

        # Frontmatter must start on line 1 if present
        for i, line in enumerate(lines[:15], 1):
            if line.strip() == "---" and i > 1 and any(x.startswith("name:") for x in lines[i : i + 4]):
                errors.append(f"Frontmatter not on line 1: {p.relative_to(ROOT)}:{i}")
                break

        # Broken table pipes check
        in_fence = False
        expected_cols = None
        for i, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                expected_cols = None
                continue
            if in_fence:
                continue
            if line.startswith("|") and line.rstrip().endswith("|"):
                cols = len(re.split(r"(?<!\\)\|", line)) - 2
                if expected_cols is None:
                    expected_cols = cols
                elif cols != expected_cols:
                    errors.append(f"Table col mismatch {p.relative_to(ROOT)}:{i} ({cols} vs {expected_cols})")
            else:
                expected_cols = None

        # Relative link check
        for m in link_re.finditer(text):
            tgt = m.group(1)
            if tgt.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            if not (p.parent / tgt).resolve().exists():
                errors.append(f"Broken link {p.relative_to(ROOT)} -> {tgt}")

        if re.search(r"v2\.0", text, re.IGNORECASE):
            errors.append(f"Stale v2.0 in {p.relative_to(ROOT)}")

    return errors


def run_prescan_eval() -> tuple[int, int, list[str]]:
    patterns = extract_fenced_regexes(PRESCAN)
    compiled = [re.compile(pat) for pat in patterns]

    expected_hits = [
        ("JSON api_key", "config.json", '"api_key": "EVAL_DUMMY_NOT_REAL_1234567890"'),
        ("OpenAI sk-proj key", "config.json", "sk-proj-EVALDUMMY0000000000000000000000"),
        ("Anthropic sk-ant key", "config.json", "sk-ant-api03-EVALDUMMY000000000000000000"),
        ("Dart authToken literal", "app.dart", 'authToken = "EVAL_DUMMY_TOKEN_ABCDEFGHIJ"'),
    ]
    negative_controls = [
        '"safe_label": "production"',
        '"timeout_ms": 5000',
        "final rows = await db.query('sales');",
    ]

    details: list[str] = []
    passed = 0
    for label, fname, needle in expected_hits:
        lines = (DEMO / fname).read_text(encoding="utf-8").splitlines()
        target_line = next(l for l in lines if needle in l)
        hit = any(r.search(target_line) for r in compiled)
        status = "PASS" if hit else "MISS"
        if hit:
            passed += 1
        details.append(f"  [{status}] {label} ({fname})")

    fp = 0
    for neg in negative_controls:
        if any(r.search(neg) for r in compiled):
            fp += 1
            details.append(f"  [FALSE_POS] {neg}")
    if fp == 0:
        details.append("  [PASS] Negative controls: 0 false positives")

    total = len(expected_hits)
    return passed, total, details + ([f"  [FAIL] {fp} false positive(s)"] if fp else [])


def main() -> int:
    hygiene_errors = check_repo_hygiene()
    passed, total, details = run_prescan_eval()

    print("=== Deterministic Hygiene Check ===")
    if hygiene_errors:
        for e in hygiene_errors:
            print("  [FAIL]", e)
    else:
        print("  [PASS] SKILL.md present, frontmatter line 1, tables valid, links valid, no v2.0")

    print("\n=== Secret Pre-Scan Regex Eval (evals/buggy_demo_app/) ===")
    for d in details:
        print(d)
    print(f"  Score: {passed}/{total} seeded secret patterns detected")
    print("\n=== Scope disclaimer ===")
    print("  NOTE: End-to-end LLM audit eval (SQLi, missing RLS, fake data, Dart crash")
    print("  semantics) is NOT executed by this script — run manually per evals/README.md.")

    failed = bool(hygiene_errors) or (passed != total) or any("FALSE_POS" in d for d in details)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
