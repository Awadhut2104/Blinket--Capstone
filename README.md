# Blinkit Delivery SLA Diagnostic

## 1. Project Overview

This project analyses Blinkit's 10-minute delivery performance across Mumbai and Bengaluru using a synthetic four-week dataset.

The main business question is:

> Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

The analysis covers:

- Data cleaning and validation
- Descriptive statistics
- Bottleneck identification
- Hypothesis testing
- Regression modelling
- Operational recommendations
- Randomised experiment design
- AI-assisted insight generation and verification

**Disclaimer:** All data is synthetic and does not represent Blinkit's actual operational performance.

---

## 2. Key Findings

Across **8,734 clean orders**, **77.9025%** were delivered within 10 minutes.

Three cluster and time-band combinations showed particularly poor performance.

| City | Cluster | Time Band | Orders | On-Time Rate |
|---|---|---|---:|---:|
| Mumbai | Andheri | Evening | 472 | 8.2627% |
| Bengaluru | Koramangala | Evening | 484 | 30.5785% |
| Bengaluru | Whitefield | Lunch | 367 | 51.4986% |

These three groups contain **1,323 orders**.

### Additional Findings

| Performance Indicator | Result |
|---|---:|
| Overall on-time delivery rate | 77.9025% |
| Mean delivery time | 8.7362 minutes |
| Median delivery time | 9.0000 minutes |
| Lowest-performing time band | Evening |
| Evening on-time rate | 54.2256% |
| Lowest-performing category | Fruits & Vegetables |
| Fruits & Vegetables on-time rate | 62.8239% |
| Lowest-performing cluster | Andheri |
| Andheri on-time rate | 64.9351% |

### Sources

- [`outputs/part_a_results.txt`](outputs/part_a_results.txt)
- [`outputs/part_b_results.txt`](outputs/part_b_results.txt)
- [`outputs/part_b_cell_table.csv`](outputs/part_b_cell_table.csv)
- [`outputs/part_b_band_table.csv`](outputs/part_b_band_table.csv)
- [`outputs/part_b_category_table.csv`](outputs/part_b_category_table.csv)
- [`outputs/part_b_cluster_table.csv`](outputs/part_b_cluster_table.csv)
- Store mapping in [`generate_data.py`](generate_data.py)

### Statistical Limitations

- Selecting the weakest groups before testing them on the same dataset may overstate the statistical evidence.
- Excluding 266 orders with missing delivery times may overstate the on-time rate if delayed orders were more likely to have missing timestamps.
- Replacing impossible values with valid-column medians may affect the observed delivery-time and distance distributions.
- Regression results establish statistical associations and cannot independently establish causation.
- The findings are limited to the supplied synthetic four-week dataset.

---

## 3. Recommended Operational Priorities

The following interventions are recommended in order of operational priority, considering estimated savings, implementation difficulty and the delivery bottlenecks identified in the analysis.

| Priority | Intervention | Estimated Minutes Saved Over Four Weeks | Decision Rationale |
|:---:|---|---:|---|
| 1 | Additional evening rider capacity | 7017.7456 | Targets the two weakest evening bottlenecks in Andheri and Koramangala. |
| 2 | Improve fruit and vegetable picking | 2960.5123 | Addresses the lowest-performing category, with an on-time rate of 62.8239%. |
| 3 | Reduce average delivery distance by 0.5 km | 9028.5037 | Offers the largest estimated savings but requires a feasibility review. |

### 3.1 Regression Scenario Assumptions

The estimates in [`outputs/part_c_results.txt`](outputs/part_c_results.txt) represent separate regression scenarios over four weeks.

| Intervention | Scenario Assumption | Orders Considered |
|---|---|---:|
| Evening rider capacity | Remove the modelled evening delivery delay | 2,757 |
| Fruits & Vegetables picking | Remove the modelled category-specific delivery delay | 1,891 |
| Shorter delivery distance | Reduce average delivery distance by 0.5 km | 8,734 |

The evening capacity estimate covers all evening orders in the dataset. The proposed rider experiment initially focuses on Andheri and Koramangala.

The estimated savings depend on the scenario assumptions. Actual improvements may differ and require experimental validation.

### 3.2 Estimated Savings vs Operational Priority

The ranking based purely on estimated minutes saved differs from the recommended implementation order.

| Intervention | Estimated Savings Rank | Operational Priority |
|---|:---:|:---:|
| Reduce average delivery distance by 0.5 km | 1 | 3 |
| Additional evening rider capacity | 2 | 1 |
| Improve fruit and vegetable picking | 3 | 2 |

Reducing average delivery distance offers the largest estimated saving. However, achieving this reduction may require changes to delivery boundaries, store locations or service coverage.

Additional evening rider capacity and improvements to the picking process can be tested sooner and directly address identified operational problems.

The complete decision rationale is available in [`docs/part_c_findings.md`](docs/part_c_findings.md).

### 3.3 Regression Model

The final regression model examines the relationship between delivery time and the following predictors:

- Number of items
- Delivery distance
- Evening-peak indicator
- Fruits & Vegetables category indicator

| Model Parameter | Value |
|---|---:|
| Number of observations | 8,734 |
| Full model R² | 0.6792 |
| Final model R² | 0.6790 |
| Explained variation | 67.90% |
| Unexplained variation | 32.10% |

The final regression model explains 67.90% of the observed variation in delivery time.

The model estimates statistical associations. Actual operational improvements require experimental validation.

Additional model results are available in:

- [`outputs/part_c_results.txt`](outputs/part_c_results.txt)
- [`outputs/part_c_regression.csv`](outputs/part_c_regression.csv)
- [`outputs/part_c_residual_by_cluster.csv`](outputs/part_c_residual_by_cluster.csv)

### 3.4 Unexplained Delivery Delays

Andheri recorded an average residual of **0.9345 minutes**, indicating that deliveries took longer than the final regression model predicted on average.

The underlying cause remains unknown and requires further investigation.

The synthetic data generator adds a queue delay at lunchtime in Whitefield. The order records alone cannot identify an operational cause. The proposed evening trial does not cover this lunch period.

### 3.5 Recommended Next Step

Conduct a randomised A/B experiment in Andheri and Koramangala during evening hours.

| Experiment Component | Description |
|---|---|
| Objective | Evaluate whether additional evening riders improve on-time delivery |
| Locations | Andheri and Koramangala |
| Time period | 19:00–22:59 |
| Randomisation unit | Individual store-evenings |
| Control group | Store-evenings operating with the usual rider roster |
| Treatment group | Store-evenings operating with additional rider capacity |
| Primary metric | Percentage of orders delivered within 10 minutes |

Randomly assign store-evenings to the control and treatment groups. Compare their on-time delivery rates before deciding whether to expand the intervention.

Additional riders may provide limited improvement if picking queues or other operational factors account for most evening delays.

Whitefield Lunch should be investigated separately.

---

## 4. Reproduce the Analysis

### 4.1 Prerequisites

Use Python 3.12 with the package versions specified in [`requirements.txt`](requirements.txt).

Run all commands from the repository root, where `helpers.py` and `generate_data.py` are located.

### 4.2 Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 4.3 Generate the Synthetic Dataset

```bash
python3 generate_data.py
```

The generator creates the following file locally:

```text
data/orders_raw.csv
```

Keep the generated `data/` directory out of Git.

### 4.4 Run the Analysis

Run the following scripts in order.

```bash
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

### 4.5 Complete Execution Sequence

```bash
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

On Windows, use `python` instead of `python3` if that is the name of your Python 3 interpreter.

```bash
python -m pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

### 4.6 Reproduction Notes

- Part A generates the raw data fingerprint and cleaning results.
- Parts B and C import `clean_orders()` from Part A and rebuild the same cleaned dataset.
- The analysis scripts generate text and CSV files in `outputs/`.
- The generated outputs can be compared with the committed files to verify reproducibility.
- Written findings, AI experiment transcripts and verification records are maintained separately.
- The supplied `generate_data.py` and `helpers.py` remain unchanged.

---

## 5. Software Environment

| Component | Version |
|---|---|
| Python | 3.12.16 |
| pandas | 2.2.3 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |

The required Python package versions are specified in [`requirements.txt`](requirements.txt).

A clean run with the versions above regenerated all ten output files. Their contents matched the text and tables displayed on GitHub. To check your own run from a clean checkout, run `git diff -- outputs/` and confirm that all ten files are present.

---

## 6. Raw Data Fingerprint

Compare the following three lines printed by Part A with [`outputs/fingerprint.txt`](outputs/fingerprint.txt) before interpreting the results.

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

A matching fingerprint confirms that these three summary values agree with the expected raw dataset.

---

## 7. Data Cleaning Rules

### 7.1 Exact Duplicates

Removing 60 duplicate rows from 9,060 raw rows while keeping the first occurrence prevents repeated orders from affecting the results.

This leaves 9,000 rows for further data-quality checks.

### 7.2 Defect Identification

Missing values, impossible values and inconsistent spellings were counted across the remaining 9,000 rows before correction.

This provides a record of the original data-quality issues.

### 7.3 Text Standardisation

Extra spaces were removed, cluster aliases were corrected and category names were standardised to ensure consistent grouping.

| Field | Distinct Spellings Before Cleaning | Distinct Values After Cleaning |
|---|---:|---:|
| Cluster | 17 | 6 |
| Category | 10 | 5 |

### 7.4 Impossible Values

Both valid-column medians were calculated on the deduplicated dataset before either replacement.

| Data Quality Issue | Affected Rows | Replacement Value |
|---|---:|---:|
| Delivery times above 90 minutes | 23 | 9.0000 minutes |
| Distances above 10 km | 42 | 1.8000 km |

These replacements limit the influence of suspected data-entry errors while retaining the affected orders.

### 7.5 Missing Delivery Times

Part A excludes the 266 rows with a missing `delivery_min` value. The remaining 8,734 orders include the 23 median-corrected delivery times described above.

The exclusion of missing outcomes may introduce selection bias if missingness is related to delivery performance.

### 7.6 Derived Fields

The following fields and indicators were created to maintain consistent definitions across the analysis:

- Order date
- Order hour
- Time band
- Standard SLA indicator
- Strict SLA indicator
- Fruits & Vegetables indicator
- Evening-peak indicator

### 7.7 Data Cleaning Summary

| Description | Row Count |
|---|---:|
| Raw orders | 9,060 |
| Exact duplicates removed | 60 |
| Orders after deduplication | 9,000 |
| Missing delivery times removed | 266 |
| **Final clean orders** | **8,734** |

### 7.8 Final Dataset Distribution

| City | Clean Orders |
|---|---:|
| Mumbai | 4,349 |
| Bengaluru | 4,385 |
| **Total** | **8,734** |

The cleaned dataset contains 28 distinct order dates, 6 clusters and 5 product categories.

Detailed cleaning results are available in [`outputs/part_a_results.txt`](outputs/part_a_results.txt).

---

## 8. Delivery Time Definitions

### 8.1 Time Bands

| Time Band | Hours |
|---|---|
| Morning | 06–10 |
| Lunch | 11–14 |
| Afternoon | 15–18 |
| Evening | 19–22 |

All hour ranges include both endpoints.

### 8.2 SLA Definitions

The standard SLA counts deliveries completed in exactly 10 minutes as on time.

| SLA Definition | On-Time Rate |
|---|---:|
| Standard rule (`delivery_min <= 10`) | 77.9025% |
| Strict rule (`delivery_min < 10`) | 65.0905% |

### 8.3 Difference Between SLA Definitions

```text
77.9025 - 65.0905 = 12.8120 percentage points
```

The difference of **12.8120 percentage points** comes from orders delivered in exactly 10 minutes.

This comparison demonstrates how the choice of SLA definition affects reported delivery performance.

---

## 9. Repository Structure and Evidence

### 9.1 Core Project Files

| File | Description |
|---|---|
| [`README.md`](README.md) | Project overview, findings and reproduction instructions |
| [`generate_data.py`](generate_data.py) | Synthetic dataset generator |
| [`helpers.py`](helpers.py) | Shared utility functions |
| [`requirements.txt`](requirements.txt) | Required Python packages and versions |

### 9.2 Analysis Scripts

| File | Description |
|---|---|
| [`code/part_a.py`](code/part_a.py) | Data fingerprinting, cleaning and validation |
| [`code/part_b.py`](code/part_b.py) | Descriptive analysis, bottleneck identification and hypothesis testing |
| [`code/part_c.py`](code/part_c.py) | Regression modelling, intervention estimates and residual analysis |

### 9.3 Part A — Definitions and Cleaning

| File | Description |
|---|---|
| [`docs/kpi_tree.md`](docs/kpi_tree.md) | KPI tree and performance definitions |
| [`docs/data_dictionary.md`](docs/data_dictionary.md) | Data dictionary |
| [`outputs/fingerprint.txt`](outputs/fingerprint.txt) | Raw data fingerprint |
| [`outputs/part_a_results.txt`](outputs/part_a_results.txt) | Data cleaning and validation results |

### 9.4 Part B — Bottlenecks and Hypothesis Testing

| File | Description |
|---|---|
| [`docs/part_b_findings.md`](docs/part_b_findings.md) | Statistical findings and interpretation |
| [`outputs/part_b_results.txt`](outputs/part_b_results.txt) | Bottleneck and hypothesis testing results |
| [`outputs/part_b_cell_table.csv`](outputs/part_b_cell_table.csv) | Cluster and time-band analysis |
| [`outputs/part_b_band_table.csv`](outputs/part_b_band_table.csv) | Time-band analysis |
| [`outputs/part_b_category_table.csv`](outputs/part_b_category_table.csv) | Category analysis |
| [`outputs/part_b_cluster_table.csv`](outputs/part_b_cluster_table.csv) | Cluster analysis |

### 9.5 Part C — Regression and Experiment Design

| File | Description |
|---|---|
| [`docs/part_c_findings.md`](docs/part_c_findings.md) | Regression findings, operational recommendations and experiment design |
| [`outputs/part_c_results.txt`](outputs/part_c_results.txt) | Regression results and intervention estimates |
| [`outputs/part_c_regression.csv`](outputs/part_c_regression.csv) | Regression model coefficients |
| [`outputs/part_c_residual_by_cluster.csv`](outputs/part_c_residual_by_cluster.csv) | Residual analysis by cluster |

### 9.6 Part D — Assistant and Verification

| File | Description |
|---|---|
| [`agent/agent_spec.md`](agent/agent_spec.md) | AI assistant specification |
| [`agent/grounding_pack.md`](agent/grounding_pack.md) | Grounding facts and response guidelines |
| [`agent/baseline_run.md`](agent/baseline_run.md) | Baseline AI experiment |
| [`agent/run_1.md`](agent/run_1.md) | Guided AI experiment |
| [`agent/verification_log.md`](agent/verification_log.md) | Claim verification and evaluation |

### 9.7 Part D — Chart Specification and Executive Decision

| File | Description |
|---|---|
| [`docs/chart_spec.md`](docs/chart_spec.md) | Chart specification |
| [`docs/executive_memo.md`](docs/executive_memo.md) | Executive decision memo |

---

## 10. AI-Assisted Insight Assistant

An AI-assisted insight assistant was evaluated to examine whether supplying verified project facts and explicit response guidelines improves the quality of answers to the business question.

Two experiments were conducted using the same business question.

| Experiment | Input | Recorded Output |
|---|---|---|
| Baseline run | Business question alone | [`agent/baseline_run.md`](agent/baseline_run.md) |
| Guided run | Agent specification, grounding pack and business question | [`agent/run_1.md`](agent/run_1.md) |

The guided experiment used the following supporting files:

- [`agent/agent_spec.md`](agent/agent_spec.md)
- [`agent/grounding_pack.md`](agent/grounding_pack.md)

The generated response was reviewed against the available project evidence to identify supported claims, unsupported claims and response defects.

The verification results are documented in [`agent/verification_log.md`](agent/verification_log.md).

---

## 11. AI Assistance Disclosure

### 11.1 Analysis Code

ChatGPT and Google Gemini assisted with Python coding, debugging and implementation across the following files:

- [`code/part_a.py`](code/part_a.py)
- [`code/part_b.py`](code/part_b.py)
- [`code/part_c.py`](code/part_c.py)

The supplied `generate_data.py` and `helpers.py` remain unchanged.

### 11.2 Recorded AI Experiments

Both the baseline and guided experiments were conducted using the free version of Google Gemini.

| Experiment | AI Tool | Method |
|---|---|---|
| Baseline experiment | Google Gemini (Free) | Business question alone |
| Guided experiment | Google Gemini (Free) | Agent specification and grounding pack followed by the same business question |

The original experiment records are available in the `agent/` directory. The [verification log](agent/verification_log.md) records 12 supported claims and one unsupported claim. It also explains the guided response count of 249 words containing letters or digits, or 260 whitespace-separated tokens including standalone symbols.

### 11.3 Additional Assistance

ChatGPT and Google Gemini assisted with drafting, editing, simplifying and reviewing written deliverables across Parts A–D, including:

- Agent specification
- Grounding pack
- Verification log
- Chart specification
- Executive memo
- README documentation
- Reproducibility checks
- GitHub commits

ChatGPT (Codex) reviewed the repository, reran the analysis, compared the ten generated outputs with the published results, and prepared the final GitHub changes. These included narrowing the missing-value filter to `delivery_min`, clarifying the Whitefield finding, updating this README and adding `.gitignore`. The two recorded assistant experiments used free Google Gemini.

---

## 12. Conclusion

The analysis identifies Andheri Evening, Koramangala Evening and Whitefield Lunch as the three weakest cluster and time-band combinations in the synthetic dataset.

Additional evening rider capacity is the recommended first intervention because it targets the two weakest evening bottlenecks and can be evaluated through a randomised experiment.

Improving fruit and vegetable picking is the second operational priority. Reducing average delivery distance offers the largest modelled time saving but requires a separate feasibility assessment.

Whitefield Lunch and the unexplained delivery delays in Andheri require further investigation.

The regression estimates provide a basis for prioritising operational experiments. Actual improvements must be measured through controlled testing before wider implementation.
