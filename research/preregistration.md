# IntelliQuery AI

## Research Pre-registration — Version 1.0

**Working title:** An Uncertainty-Aware Clarification Framework for Improving Text-to-SQL Accuracy and Reducing User Interruptions.

**Project:** IntelliQuery AI
**Study type:** Controlled empirical evaluation
**Status:** Proposed research protocol - experiments not yet conducted.

---

## 1. Research Problem

Traditional Text-to-SQL systems convert natural-language questions into SQL queries. However, user questions can be ambiguous, incomplete, or open to multiple interpretations.

For example:

"Show me the best customers."

The term "best" could refer to highest spending, most frequent purchases, or highest average order value.

A system that generates SQL without resolving this ambiguity may produce an incorrect result.

This project investigates whether an uncertainty-aware clarification mechanism can improve query correctness while avoiding unnecessary interruptions.

## 2. Research Question

Does an uncertainty-aware clarification mechanism improve Text-to-SQL execution accuracy while minimising unnecessary clarification questions?

## 3. Research Hypotheses

**H1 — Execution accuracy**

The full clarification-aware system (C) will achieve higher execution accuracy on genuinely ambiguous questions than the no-clarification baselines (A and B).

**H2 — Unnecessary clarification**

On clear questions, the full system will maintain an unnecessary clarification rate of no more than 10%.

The 10% threshold is a proposed acceptance criterion and must be frozen before the final evaluation.

**H3 — Schema retrieval**

Adding schema retrieval will improve SQL generation performance compared with direct LLM-to-SQL generation on schema-dependent questions.

**H4 — Accuracy-interruption trade-off**

The full system will demonstrate a more favourable relationship between execution accuracy and clarification frequency than the baseline approaches.

## 4. Experimental Systems

Four systems will be evaluated under controlled conditions.

| System | Description                              |
| ------ | ---------------------------------------- |
| A      | LLM directly generates SQL               |
| B      | LLM + schema retrieval + SQL generation  |
| D      | Single clarification-aware LLM prompt    |
| C      | Full IntelliQuery clarification pipeline |

System C will include schema retrieval, ambiguity detection, clarification generation, context retention, SQL validation and controlled execution.

## 5. Dataset Strategy

Three categories of data will be used.

**Established benchmarks**

- Spider 1.0: Cross-domain Text-to-SQL evaluation.
- BIRD Mini-Dev: Database-grounded Text-to-SQL evaluation.
- Spider 2.0: Advanced enterprise evaluation, introduced after the core system is functional.

**Custom IntelliQuery dataset**

An initial pilot target of 200 annotated examples:

- 70 clear questions.
- 50 ambiguous questions.
- 40 incomplete questions.
- 40 adversarial questions.

Each example will include the question, database schema, ambiguity label, expected clarification, simulated response, expected SQL and safety label where applicable.

The dataset will be versioned and accompanied by an annotation guide and dataset card.

## 6. Evaluation Metrics

**SQL performance**

- Execution accuracy.
- SQL validity.
- Query failure rate.

**Clarification performance**

- Clarification precision.
- Clarification recall.
- Unnecessary clarification rate.
- Clarification frequency.

**User-task performance**

- Task completion rate.
- Number of clarification turns.

**Operational performance**

- Response latency.
- Model token consumption.
- Estimated API cost.

**Security performance**

- Prohibited query rejection rate.
- Unauthorized data access tests.
- SQL policy violation rate.

Security performance will be reported separately from ordinary SQL execution accuracy.

## 7. Experimental Protocol

1. Prepare and validate the datasets.
2. Define development and test splits before model tuning.
3. Freeze the model versions, prompts, temperatures and configurations for each experiment.
4. Evaluate all four systems on comparable examples.
5. Use development data for prompt and threshold selection.
6. Reserve test data for final evaluation.
7. Calculate paired performance comparisons and bootstrap confidence intervals.
8. Perform per-category analysis.
9. Manually inspect approximately 50 failures and classify their causes.
10. Conduct ablation studies by removing individual system components.

All experiments will be reproducible through versioned configurations and a single evaluation command, such as `make eval`.

## 8. Statistical Analysis

Results will include:

- Overall performance.
- Clear, ambiguous, incomplete and adversarial question breakdowns.
- Paired system comparisons.
- Bootstrap confidence intervals.
- Accuracy-versus-clarification-frequency curves.
- Error-category analysis.

The evaluation will distinguish statistical evidence from practical significance.

## 9. Security and Ethical Considerations

The system will use read-only database credentials for generated analytical queries.

SQLGlot validation and backend-enforced database permissions will be used to restrict unsafe operations.

Sensitive data will not be included in model prompts or unnecessary application logs.

Benchmark licenses, dataset provenance and redistribution requirements will be reviewed before publication.

## 10. Expected Deliverables

1. Public IntelliQuery AI GitHub repository.
2. Working Text-to-SQL application.
3. Custom clarification dataset with a Hugging Face dataset card.
4. Reproducible evaluation pipeline.
5. Experimental results and error analysis.
6. Four-to-six-page technical research report.
7. Demonstrable application and short technical demo.

## 11. Limitations

The initial custom dataset will be relatively small and may not represent all real-world database environments.

Performance may vary across LLM providers, model versions, database schemas and SQL dialects.

Results will be reported with these limitations rather than generalised beyond the evaluated conditions.

---

**Research status:** Planned. No experimental results or performance improvements are claimed in this document.

**Version:** 1.0
**Next action:** Review, approve and commit the research protocol before conducting experiments.
