# IntelliQuery AI — Research Hypotheses

**Version:** 1.0  
**Status:** Proposed — not experimentally validated.

## H1 — Execution Accuracy

The full clarification-aware system (C) will achieve higher SQL execution accuracy on genuinely ambiguous questions than systems A and B.

**Independent variable:** Clarification mechanism.

**Dependent variable:** SQL execution accuracy.

**Comparison:** A vs C and B vs C.

## H2 — Unnecessary Clarification

On clear questions, System C will maintain an unnecessary clarification rate of no more than 10%.

**Independent variable:** Clarification decision threshold.

**Dependent variable:** Percentage of clear questions unnecessarily interrupted.

**Acceptance criterion:** At most 10% on the frozen test set.

## H3 — Schema Retrieval

Adding schema retrieval will improve SQL generation performance on schema-dependent questions compared with direct LLM-to-SQL generation.

**Comparison:** System A vs System B.

**Dependent variable:** Execution accuracy.

## H4 — Accuracy-Interruption Trade-off

System C will demonstrate a more favourable relationship between SQL execution accuracy and clarification frequency than the baseline systems.

**Measurements:**
- Execution accuracy.
- Clarification frequency.
- Unnecessary clarification rate.
- Accuracy-versus-interruption curve.

## Interpretation

All hypotheses are predictions, not established findings.

The final report will include supporting results, negative results, confidence intervals and limitations.