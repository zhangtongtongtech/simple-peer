#!/usr/bin/env python3
"""Read-only mechanical manuscript auditor for the simple-peer skill.

Inspects word counts, sequential bracketed citation order, reference-list
formatting hygiene, US/UK spelling drift, long sentences, and antithesis
rhetorical cadence using Python's standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SPELLING_PAIRS: list[tuple[str, str, str]] = [
    ("analyze/analyse", r"\banalyz(ed|ing|e|es)\b", r"\banalys(ed|ing|e|es)\b"),
    ("hemorrhagic/haemorrhagic", r"\bhemorrhag(e|ic|ed|ing)\b", r"\bhaemorrhag(e|ic|ed|ing)\b"),
    ("tumor/tumour", r"\btumors?\b", r"\btumours?\b"),
    ("characterize/characterise", r"\bcharacteriz(ed|ing|e|es|ation)\b", r"\bcharacteris(ed|ing|e|es|ation)\b"),
    ("generalize/generalise", r"\bgeneraliz(ed|ing|e|es|ation)\b", r"\bgeneralis(ed|ing|e|es|ation)\b"),
    ("center/centre", r"\bcenters?\b", r"\bcentres?\b"),
    ("behavior/behaviour", r"\bbehaviors?\b", r"\bbehaviours?\b"),
    ("edema/oedema", r"\bedema\b", r"\boedema\b"),
    ("anesthesia/anaesthesia", r"\banesthesi(a|zed)\b", r"\banaesthesi(a|sed)\b"),
]

ANTITHESIS_PATTERNS: list[tuple[str, str]] = [
    ("comma_not", r",\s+not\s+(?:only|merely|simply|just\s+a|a|an|the|to|in|by|for|about)\b"),
    ("rather_than", r"\brather than\b"),
    ("instead_of", r"\binstead of\b"),
]


def split_sections(text: str) -> tuple[str, str]:
    """Split manuscript into pre-references body and references block."""
    match = re.search(r"(?im)^(?:#+\s*)?references\s*$", text)
    if not match:
        return text, ""
    return text[: match.start()], text[match.start() :]


def expand_citation_group(group: str) -> list[int]:
    """Expand bracket contents like '1, 3–5, 8' into ordered integers."""
    cleaned = re.sub(r"\s+", "", group)
    if not re.fullmatch(r"\d+(?:[-–—]\d+)?(?:,\d+(?:[-–—]\d+)?)*", cleaned):
        return []
    nums: list[int] = []
    for part in cleaned.split(","):
        range_match = re.fullmatch(r"(\d+)[-–—](\d+)", part)
        if range_match:
            start, end = int(range_match.group(1)), int(range_match.group(2))
            if start <= end and (end - start) <= 100:
                nums.extend(range(start, end + 1))
        else:
            nums.append(int(part))
    return nums


def audit_citations(body_text: str, refs_text: str) -> dict[str, Any]:
    """Check sequential first-appearance order and reference list coverage."""
    seen: set[int] = set()
    first_appearance_order: list[int] = []
    out_of_order: list[dict[str, Any]] = []
    max_seen = 0

    for match in re.finditer(r"\[([0-9,\s\-–—]+)\]", body_text):
        nums = expand_citation_group(match.group(1))
        for num in nums:
            if num not in seen:
                seen.add(num)
                first_appearance_order.append(num)
                if num > max_seen + 1:
                    out_of_order.append(
                        {
                            "cited": num,
                            "expected_max_next": max_seen + 1,
                            "bracket": match.group(0),
                        }
                    )
                if num > max_seen:
                    max_seen = num

    ref_numbers: list[int] = []
    all_caps_refs: list[int] = []
    hyphen_page_refs: list[int] = []
    missing_doi_ahead: list[int] = []

    if refs_text:
        for line in refs_text.splitlines():
            m = re.match(r"^\s*(\d+)\.\s+(.+)$", line)
            if not m:
                continue
            ref_num = int(m.group(1))
            entry = m.group(2)
            ref_numbers.append(ref_num)

            # Heuristic: check title segment (between first '. ' and next '. ')
            parts = entry.split(". ")
            if len(parts) >= 2:
                title = parts[1]
                alpha_chars = [c for c in title if c.isalpha()]
                if len(alpha_chars) >= 12 and sum(c.isupper() for c in alpha_chars) / len(alpha_chars) > 0.85:
                    all_caps_refs.append(ref_num)

            if re.search(r":\s*[A-Za-z]?\d+-[A-Za-z]?\d+\.?$", entry):
                hyphen_page_refs.append(ref_num)

            lowered = entry.lower()
            if ("ahead of print" in lowered or "preprint" in lowered or "biorxiv" in lowered or "medrxiv" in lowered):
                if "doi" not in lowered and "10." not in lowered:
                    missing_doi_ahead.append(ref_num)

    upper_bound = max(ref_numbers) if ref_numbers else max_seen
    uncited = [n for n in range(1, upper_bound + 1) if n not in seen]

    return {
        "unique_cited_count": len(seen),
        "max_cited_number": max_seen,
        "reference_list_count": len(ref_numbers),
        "out_of_order_first_appearances": out_of_order,
        "uncited_numbers_up_to_max": uncited,
        "all_caps_title_refs": all_caps_refs,
        "hyphen_page_range_refs": hyphen_page_refs,
        "missing_doi_ahead_or_preprint_refs": missing_doi_ahead,
    }


def audit_spelling(text: str) -> list[dict[str, Any]]:
    """Detect mixed US/UK spelling pairs."""
    findings: list[dict[str, Any]] = []
    for label, us_pat, uk_pat in SPELLING_PAIRS:
        us_hits = re.findall(us_pat, text, flags=re.IGNORECASE)
        uk_hits = re.findall(uk_pat, text, flags=re.IGNORECASE)
        if us_hits and uk_hits:
            findings.append(
                {
                    "pair": label,
                    "us_count": len(us_hits),
                    "uk_count": len(uk_hits),
                }
            )
    return findings


def audit_cadence(body_text: str) -> dict[str, Any]:
    """Flag long sentences (>55 words) and antithesis cadence counts."""
    # Exclude figure/table blocks if clearly separated? Keep full body_text but split safely on sentence ends.
    normalized = re.sub(r"\s+", " ", body_text).strip()
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", normalized)
    long_sentences: list[dict[str, Any]] = []
    for s in sentences:
        words = s.split()
        if len(words) > 55:
            preview = " ".join(words[:14]) + " ... " + " ".join(words[-6:])
            long_sentences.append({"word_count": len(words), "preview": preview})

    antithesis_counts: dict[str, int] = {}
    for name, pat in ANTITHESIS_PATTERNS:
        antithesis_counts[name] = len(re.findall(pat, body_text, flags=re.IGNORECASE))

    return {
        "long_sentences_over_55_words": long_sentences,
        "antithesis_pattern_counts": antithesis_counts,
        "antithesis_total": sum(antithesis_counts.values()),
    }


def run_audit(text: str) -> dict[str, Any]:
    """Run all mechanical checks on manuscript text."""
    body_text, refs_text = split_sections(text)
    total_words = len(text.split())
    body_words = len(body_text.split())
    return {
        "word_counts": {
            "total_words": total_words,
            "pre_references_words": body_words,
            "references_section_found": bool(refs_text),
        },
        "citations": audit_citations(body_text, refs_text),
        "spelling_drift": audit_spelling(text),
        "prose_cadence": audit_cadence(body_text),
    }


def format_markdown(report: dict[str, Any]) -> str:
    """Render audit dictionary as compact Markdown."""
    wc = report["word_counts"]
    cit = report["citations"]
    cad = report["prose_cadence"]
    lines = [
        "# Simple-Peer Quick Mechanical Audit",
        "",
        "## Word Counts",
        f"- Total words: {wc['total_words']}",
        f"- Pre-references words (incl. title/abstract/tables/legends): {wc['pre_references_words']}",
        f"- References section detected: {wc['references_section_found']}",
        "",
        "## Citations & References",
        f"- Unique cited numbers: {cit['unique_cited_count']} (max cited: {cit['max_cited_number']}, listed refs: {cit['reference_list_count']})",
        f"- Out-of-order first appearances: {cit['out_of_order_first_appearances'] or 'None'}",
        f"- Uncited numbers up to max: {cit['uncited_numbers_up_to_max'] or 'None'}",
        f"- ALL CAPS reference titles: {cit['all_caps_title_refs'] or 'None'}",
        f"- Hyphen page ranges (`:` + `-`): {cit['hyphen_page_range_refs'] or 'None'}",
        f"- Ahead-of-print/preprint missing DOI: {cit['missing_doi_ahead_or_preprint_refs'] or 'None'}",
        "",
        "## Spelling Drift (Mixed US/UK)",
    ]
    if report["spelling_drift"]:
        for item in report["spelling_drift"]:
            lines.append(f"- {item['pair']}: US={item['us_count']}, UK={item['uk_count']}")
    else:
        lines.append("- None detected")

    lines.extend(
        [
            "",
            "## Prose Cadence",
            f"- Antithesis pattern hits: {cad['antithesis_total']} {cad['antithesis_pattern_counts']}",
            f"- Sentences >55 words ({len(cad['long_sentences_over_55_words'])}):",
        ]
    )
    if cad["long_sentences_over_55_words"]:
        for ls in cad["long_sentences_over_55_words"]:
            lines.append(f"  - [{ls['word_count']}w] {ls['preview']}")
    else:
        lines.append("  - None")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Mechanical audit helper for simple-peer.")
    parser.add_argument("input", help="Path to manuscript text/markdown file, or '-' for stdin.")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of Markdown.")
    args = parser.parse_args()

    if args.input == "-":
        text = sys.stdin.read()
    else:
        path = Path(args.input)
        if not path.is_file():
            print(f"Error: file not found: {path}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8")

    report = run_audit(text)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
