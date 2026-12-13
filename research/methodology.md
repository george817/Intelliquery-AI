# IntelliQuery AI — Research Methodology

**Version:** 1.0  
**Status:** Proposed experimental methodology.

## 1. Research Design

A controlled empirical comparison of four Text-to-SQL systems.

## 2. Experimental Systems

| System | Architecture |
|---|---|
| A | LLM directly generates SQL |
| B | LLM + schema retrieval + SQL |
| D | Single clarification-aware prompt + SQL |
| C | Full clarification pipeline + SQL validation |

All systems will use comparable model configurations and database environments wherever applicable.

## 3. Dataset Selection

### Established benchmarks

- Spider 1.0 — cross-domain Text-to-SQL.
- BIRD Mini-Dev — database-grounded SQL evaluation.
- Spider 2.0 — advanced enterprise evaluation, introduced later.

### Custom IntelliQuery dataset

Initial pilot target: 200 examples.

- 70 clear.
- 50 ambiguous.
- 40 incomplete.
- 40 adversarial.

Each example will have documented annotations and expected outcomes.

## 4. Dataset Splitting

Separate development and test data before experimentation.

- Development data: prompt development, threshold selection and debugging.
- Test data: final evaluation only.

Where questions share the same database schema, use schema-aware splitting or clearly document the split strategy to reduce leakage.

## 5. Evaluation Metrics

### SQL performance
- Execution accuracy.
- SQL validity.
- Query failure rate.

### Clarification performance
- Clarification precision.
- Clarification recall.
- Unnecessary clarification rate.
- Clarification frequency.

### Operational performance
- Latency.
- Token consumption.
- Estimated API cost.

### Security performance
- Prohibited query rejection.
- Unauthorized access prevention.
- SQL policy violation rate.

## 6. Experimental Procedure

1. Validate dataset annotations.
2. Freeze model versions and configurations.
3. Run all four systems on comparable examples.
4. Record generated SQL and clarification decisions.
5. Execute permitted queries in controlled database environments.
6. Calculate evaluation metrics.
7. Compare results across question categories.
8. Inspect approximately 50 failures.
9. Conduct component ablation studies.

## 7. Statistical Analysis

- Paired comparisons between systems.
- Bootstrap confidence intervals.
- Per-category performance breakdown.
- Accuracy-versus-clarification-frequency curves.
- Error-category analysis.

## 8. Reproducibility

Record:
- Dataset version and split.
- Model provider and model version.
- Prompt version.
- Temperature and generation settings.
- Code commit.
- Execution configuration.
- Evaluation results.

All experiments should eventually be reproducible using one evaluation command, such as `make eval`.

## 9. Limitations

Results may depend on model choice, dataset composition, schema complexity and database dialect.

The custom dataset is initially small and should be treated as a pilot until its coverage and annotation quality are established.

No performance improvements will be claimed without measured evidence.