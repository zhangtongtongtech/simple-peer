# Simple Peer Audit Checklists & Output Templates

Reference guide loaded by `simple-peer` for Stage 1–5 execution.

---

## 1. Consistency Sweep Dimensions (Stage 1)

Check all six axes systematically across Abstract, Main Text, Figures/Legends, Tables/Footnotes, Declarations, and References:

| Axis | What to Inspect | Common Failure Modes |
|---|---|---|
| **Revision Accretion & Drift** | Claims updated in Abstract/one section vs remaining sections, legends, and table footnotes | New pathway/caveat added to Abstract or Section 2, omitted from Section 1.1, Fig. 1, or Table footnotes |
| **Numeric & Time-Window Reconciliation** | Cohort sizes, effect sizes, cutoffs, durations, bed/item counts | Title says "seven beds" while table lists 8 rows (1 non-vascular); time window in legend contradicts primary paper |
| **Sequential Citation Order** | First appearance of `[1]..[N]` in body **and** tables/figures at their first callout | `[11]` appearing before `[9–10]`; table-internal `[77]` called in Section 3.2 before main-text Section 4.6 |
| **Nomenclature & Abbreviations** | Full expansion at first use; consistent family prefixes; complete Abbreviations list | Dropping `matrix` in `metalloproteinase-9`; stray `MMP24` in one table; unexpanded `CI` or unglossed symbols (`ΔIIIS`) |
| **Spelling & Register** | Single English variety (`en-US` vs `en-GB`); formal academic tone | Stray `analysed` in an American-English manuscript; colloquial phrases (`not yet usable by anyone`) |
| **Reference Hygiene** | Uniform title case (Sentence case for Vancouver/BMC), punctuation, DOIs, author parsing | ALL CAPS titles; mixed Title/Sentence case; hyphens instead of en-dashes (`S118-S125`); missing DOI on `ahead of print`; degree tokens (`D.V.M.`) parsed as initials |

---

## 2. High-Risk Citation Spot-Check Rubric (Stage 2)

Prioritize **8–16 citations** falling into any of these risk categories:
1. Core thesis anchors (papers cited in Abstract, Conclusions, or as sole support for a section's central claim).
2. Exact numerical assertions (sample size, correlation $r$, OR/aOR, AUC, fold-change, time window).
3. Counter-intuitive or field-challenging claims (negative clinical trials, inverse correlations, opposite organ directions).
4. Recent papers (last 2 years) and non-peer-reviewed preprints.
5. "No study has..." or "only study of its kind" negative claims.

**Verdict Scale** (zero fabrication; base strictly on retrieved abstracts/full text):
- **`VERIFIED`**: Existence confirmed; retrieved source directly supports the exact claim, direction, and numbers.
- **`MINOR_DRIFT`**: Source exists and broadly supports the claim, but wording slightly overgeneralizes scope, subgroup, or secondary details.
- **`MAJOR_MISMATCH`**: Source contradicts the manuscript's claim, number, or timing (e.g., claiming "no time reported" when explicit time points appear in the source), or attributes an intervention to the wrong paper in a multi-citation group.
- **`UNVERIFIABLE`**: Paywalled full text or insufficient abstract detail prevents verifying the specific quantitative claim.

---

## 3. Figure & Table Visual-Argument Audit (Stage 3)

Evaluate figures/legends and tables against these criteria:
- **Hard Failures (trigger `REDESIGN`)**:
  - Factual contradiction with main text or primary reference (omitted pathway, wrong timing).
  - Decorative elements that encode no data (e.g., identical schematic vessels placed symmetrically on two panels with a disclaimer that neither reflects state).
  - Header vs content mismatch (e.g., `Vascular bed` header containing an explicit non-vascular epithelial row).
  - Critical multi-step bottleneck or multi-axis framework explained solely via dense prose and long text tables when a schematic would clarify inference.
- **Audit Statuses**:
  - `APPROVE`: Accurate, aligned with text, clear visual hierarchy.
  - `APPROVE_WITH_CHANGES`: Structure sound; minor label, footnote, or header corrections needed.
  - `REDESIGN`: Hard failure present; provide a concrete layout/encoding replacement spec.

---

## 4. Redundancy & Style Cadence Markers (Stage 1)

Distinguish substantive rigor from structural bloat and synthetic cadence:
- **Structural Redundancy**:
  - Same anchor citation summarized in full >3 times across Background, body, tables, and Conclusions (fix: state full details once, back-reference concisely thereafter).
  - Stub subsections (<80 words) repeating an earlier paragraph (fix: merge into parent/adjacent section).
- **Prose Cadence**:
  - High density of aphoristic antithesis constructions (`"X, not Y"`, `"X rather than Y"`, `"A; it says nothing about B"`) creating a monotonous rhetorical beat (fix: keep the 4–6 sharpest contrasts and convert the rest to direct declarative sentences).
  - Overly long multi-clause/semicolon sentences (>55 words) impairing readability.
  - *Policy*: Never report an invented AI-score percentage. If calibrated quantitative detection is desired, advise invoking `local-ai-detect`.

---

## 5. Output Templates (Stage 5)

### A. 7-Dimension Scorecard (with optional R1→R2 Delta)

| 评估维度 | 本轮评分 ( / 5) | 上轮评分 (R2+填写) | 核心评语 |
|---|---:|---:|---|
| 创新性与立意 | | | |
| 科学严谨性与证据边界 | | | |
| 逻辑架构与冗余控制 | | | |
| 参考文献真实性与规范性 | | | |
| 图表设计与视觉叙事 | | | |
| 语言风格与 AI 特征 | | | |
| 投稿就绪度 | | | |

### B. R1 → R2 Change Verification Ledger (R2+ Mode Only)

| 改动项 | 新稿实际位置与变动 | 回归校验结果（通过 / 存在偏差） |
|---|---|---|
| | | |

### C. Formal Peer Review Report Structure (Manuscript Language)

- **Recommendation**: `Accept` / `Minor Revision` / `Major Revision` / `Reject`
- **Summary to the Editor and Authors**: 1–2 paragraphs summarizing contribution, strengths, and overarching gaps.
- **Major Comments** (numbered `1, 2, ...`): Substantive scientific flaws, internal contradictions, clinical/mechanistic blind spots, missing methodological transparency, figure architecture, and structural redundancy.
- **Minor Comments** (numbered `1, 2, ...`): Citation order, nomenclature, table headers, abbreviations, spelling consistency, reference formatting, and submission metadata.

### D. Actionable Revision Checklist (`P0–P3`, Chinese Default)

Order strictly from `P0` (blocking scientific/factual contradictions) → `P1` (substantive scientific/methodological additions) → `P2` (visual redesign & structural tightening) → `P3` (nomenclature, references, copyediting & metadata).

| 状态 | 编号 | 优先级 | 精准定位 | 问题摘要 | 具体修改动作 | 验收标准 |
|---|---|---|---|---|---|---|
| [ ] | R-01 | **P0** | | | | |
