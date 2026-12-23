---
name: simple-peer
description: >-
  Run a fast, non-blocking, systematic manuscript audit, formal peer review, and
  prioritized P0-P3 revision checklist in a single pass. Trigger when the user
  invokes /simple-peer or asks for a systematic review/audit of a manuscript,
  simulated peer review (R1 initial or R2+ re-review/regression check), or an
  actionable revision checklist for research or review articles.
---

# Simple Peer (`/simple-peer`)

Execute a complete, non-blocking manuscript evaluation—combining technical consistency auditing, high-risk citation spot-checking, visual-display critique, formal peer review, and a prioritized `P0–P3` revision checklist—in one turn.

## Execution Contract (Immediate Start, Zero Blocking Intake)

1. **Start immediately**: As soon as manuscript text or a file path is provided (via `/simple-peer` or natural language), run the full 5-stage pipeline directly without asking intake questions or pausing between stages.
2. **Only block when input is missing**: Ask for the manuscript text or file path only if neither is present in the prompt or current conversation context.
3. **Auto-detect review round**:
   - **R1 Mode (Initial Review)**: When evaluating a manuscript for the first time.
   - **R2+ Mode (Re-Review / Regression Check)**: Automatically activated when an earlier draft was already reviewed in the conversation or two versions (`V1` vs `V2`) are supplied.
4. **Output language rule**:
   - Write **Part 1 (Editorial & Technical Audit)** and **Part 3 (Actionable Revision Checklist)** in **Chinese** by default (or match the user's language if explicitly requested).
   - Write **Part 2 (Formal Peer Review Report)** in the **manuscript's submission language** (English for English SCI manuscripts; Chinese for Chinese manuscripts) unless the user specifies otherwise.

## References & Tools

- Load [audit-checklists.md](./references/audit-checklists.md) for detailed sweep dimensions, citation-verification verdicts, visual-audit rules, style-cadence markers, and output templates.
- Run [quick_audit.py](./scripts/quick_audit.py) locally (read-only, zero network calls) whenever manuscript text or a file path is available.

## 5-Stage Non-Blocking Pipeline

### Stage 1 — Mechanical & Consistency Sweep
1. Run `python3 <skill_dir>/scripts/quick_audit.py <file_or_dash>` (pass text via stdin with `-` when working from pasted text) to obtain deterministic counts and flags.
2. Cross-check the full text against [audit-checklists.md](./references/audit-checklists.md):
   - **Numeric & cross-section reconciliation**: Verify sample sizes, time windows, percentages, and mechanistic claims match across Abstract, main text, tables, and figure legends (catching revision-accretion drift).
   - **Sequential citation order**: Check numbered citations (`[1]`, `[1–3]`) for strict order of first appearance across both main text and table/figure callout positions.
   - **Nomenclature & abbreviation ledger**: Flag dropped prefixes (e.g., `metalloproteinase-9` vs `matrix metalloproteinase-9`), undefined abbreviations, and unglossed specialist notation.
   - **Spelling & register consistency**: Flag US/UK drift and overly colloquial phrasing.
   - **Reference list hygiene**: Flag ALL CAPS titles, Title Case vs Sentence case mixing, hyphen vs en-dash page ranges, missing DOIs on ahead-of-print/preprint entries, and author-name parsing artifacts.
   - **Redundancy & prose cadence**: Flag repeated anchor-study summaries, stub subsections, >55-word compound sentences, and overused antithesis templates (`"X, not Y"` / `"rather than"`). Never fabricate AI-probability percentages; if the user wants quantitative AI detection, recommend running the offline `local-ai-detect` skill separately.

### Stage 2 — High-Risk Citation Verification
Select **8–16 high-risk citations** (central thesis claims, counter-intuitive findings, exact sample sizes/cutoffs/effect sizes/timings, recent 2-year articles or preprints, and "no study has shown" negative claims). Verify **existence** and **claim-support accuracy** via web/PubMed search.
- Classify each checked citation using the 4-tier rubric in [audit-checklists.md](./references/audit-checklists.md): `VERIFIED`, `MINOR_DRIFT`, `MAJOR_MISMATCH`, or `UNVERIFIABLE`.
- Never invent PMIDs, DOIs, sample sizes, or findings; mark inaccessible paywalled details `UNVERIFIABLE`.

### Stage 3 — Figure & Table Visual-Argument Audit
Inspect supplied figures (or figure legends when images are absent) and all tables:
- Check for factual contradictions against the main text or cited primary studies.
- Flag decorative zero-encoding elements, equal-sized cards for unequal evidence, and column-header vs row-count mismatches.
- Identify missing conceptual/mechanistic figures needed to relieve dense text.
- Assign a visual status (`APPROVE`, `APPROVE_WITH_CHANGES`, or `REDESIGN`).

### Stage 4 — R2+ Delta & Regression Check (Auto-Enabled in Re-Review Mode)
When evaluating a revised draft (`V2+`):
1. Build an explicit `V(n-1) → V(n)` change ledger verifying each claimed edit.
2. Run a regression check to ensure renumbering, deletions, or reframing did not break cross-references, footnotes, or adjacent claims.
3. Track unresolved prior comments and surface any newly introduced inaccuracies.

### Stage 5 — Unified 3-Part Deliverable
Present the completed review strictly in three structured parts using the templates in [audit-checklists.md](./references/audit-checklists.md):
1. **第一部分：系统性审阅报告（Editorial & Technical Audit）** — manuscript profile (plus R1→R2 change verification in R2+ mode), 7-dimension scorecard, consistency/technical defect list, citation spot-check summary, display audit, and redundancy/style-cadence diagnosis.
2. **第二部分：同行评审意见书（Formal Peer Review Report）** — Recommendation (`Accept` / `Minor Revision` / `Major Revision` / `Reject`), Summary to the Editor and Authors, numbered Major Comments (including scientific blind spots and Devil's Advocate challenges), and numbered Minor Comments.
3. **第三部分：可执行修改清单（Actionable Revision Checklist）** — Priority-sorted checkbox table (`P0` → `P3`) with exact locations, concrete edit actions, and verification criteria so the author can execute and check off every item before the next submission.
