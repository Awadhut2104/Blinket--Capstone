# Blinkit Delivery SLA Diagnostic

## 1. Project Overview

This project analyses Blinkit's 10-minute delivery performance across Mumbai and Bengaluru using a synthetic four-week dataset.

The main business question is:

> Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

The analysis covers:

- Data cleaning
- Descriptive statistics
- Hypothesis testing
- Regression modelling
- Operational recommendations
- An AI-assisted insight assistant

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

### Sources

- [`outputs/part_a_results.txt`](outputs/part_a_results.txt)
- [`outputs/part_b_results.txt`](outputs/part_b_results.txt)
- [`outputs/part_b_cell_table.csv`](outputs/part_b_cell_table.csv)
- Store mapping in [`generate_data.py`](generate_data.py)

> **Statistical limitation:** Selecting the weakest groups before testing them on the same dataset overstates the statistical evidence.

---

## 3. Recommended Operational Priorities

| Priority | Intervention | Estimated Minutes Saved Over Four Weeks | Decision Rationale |
|:---:|---|---:|---|
| 1 | Additional evening rider capacity | 7017.7456 | Targets the two weakest evening bottlenecks. |
| 2 | Improve fruit and vegetable picking | 2960.5123 | Addresses the lowest-performing category, with an on-time rate of 62.8239%. |
| 3 | Reduce average delivery distance by 0.5 km | 9028.5037 | Offers the largest estimated savings but requires a feasibility review. |

The estimates in [`outputs/part_c_results.txt`](outputs/part_c_results.txt) represent separate regression scenarios.

Operational priorities also consider implementation difficulty, as explained in [`docs/part_c_findings.md`](docs/part_c_findings.md).

### Regression Model

The final regression model has an **R-squared of 0.6790**.

Its findings establish statistical associations. Actual improvements require experimental validation.

### Recommended Next Step

The recommended next step is a randomised A/B experiment comparing additional evening riders with the usual roster in:

- Andheri
- Koramangala

> **Whitefield Lunch requires a separate investigation. Its cause remains unknown.**

---

## 4. Reproduce the Analysis

Use Python 3.12 with the package versions specified in [`requirements.txt`](requirements.txt).

Run the following commands in order from the repository root, where `helpers.py` is located.

```bash
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

On Windows, use `python` instead of `python3` if that is the name of your Python 3 interpreter.

### Reproduction Notes

- The generator creates `data/orders_raw.csv` locally.
- Keep the generated `data/` directory out of Git.
- Part A generates the fingerprint and cleaning results.
- Parts B and C import `clean_orders()` from Part A and rebuild the same cleaned dataset.
- The scripts recreate the text and CSV files in `outputs/`.
- Written findings and chat transcripts are maintained separately.

---

## 5. Tested Environment

| Component | Version |
|---|---|
| Python | 3.12.16 |
| pandas | 2.2.3 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |

The reproduction check started without generated data or outputs and reproduced all ten committed output files byte for byte.

---

## 6. Raw Data Fingerprint

Compare the following three lines printed by Part A with [`outputs/fingerprint.txt`](outputs/fingerprint.txt) before interpreting the results.

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

---

## 7. Data Cleaning Rules

### 7.1 Exact Duplicates

Removing 60 duplicate rows from 9,060 raw rows while keeping the first occurrence prevents repeated orders from affecting the results.

### 7.2 Defect Identification

Counting missing values, impossible values and inconsistent spellings across the remaining 9,000 rows before correction provides a reliable record of data-quality issues.

### 7.3 Text Standardisation

Removing extra spaces, correcting cluster aliases and standardising category names ensures consistent grouping across 6 clusters and 5 categories.

### 7.4 Impossible Values

Both valid-column medians were calculated on the deduplicated dataset before either replacement.

| Data Quality Issue | Affected Rows | Replacement Value |
|---|---:|---:|
| Delivery times above 90 minutes | 23 | 9.0000 minutes |
| Distances above 10 km | 42 | 1.8000 km |

These replacements limit the influence of typing errors.

### 7.5 Missing Delivery Times

Removing 266 rows with blank delivery times leaves 8,734 observed outcomes and avoids introducing artificial delivery times that could bias the results.

### 7.6 Derived Fields

Creating consistent date, hour, time-band, SLA, category and evening-peak indicators ensures that all subsequent analyses follow the same definitions.

### Data Cleaning Summary

| Description | Row Count |
|---|---:|
| Raw orders | 9,060 |
| Exact duplicates removed | 60 |
| Orders after deduplication | 9,000 |
| Missing delivery times removed | 266 |
| **Final clean orders** | **8,734** |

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

This difference comes from orders delivered in exactly 10 minutes.

---

## 9. Where to Find the Evidence

### Part A — Definitions and Cleaning

| File | Description |
|---|---|
| [`docs/kpi_tree.md`](docs/kpi_tree.md) | KPI tree |
| [`docs/data_dictionary.md`](docs/data_dictionary.md) | Data dictionary |
| [`outputs/fingerprint.txt`](outputs/fingerprint.txt) | Raw data fingerprint |
| [`outputs/part_a_results.txt`](outputs/part_a_results.txt) | Data cleaning results |

### Part B — Bottlenecks and Hypothesis Testing

| File | Description |
|---|---|
| [`docs/part_b_findings.md`](docs/part_b_findings.md) | Statistical findings |
| [`outputs/part_b_results.txt`](outputs/part_b_results.txt) | Hypothesis testing and analysis results |
| [`outputs/part_b_cell_table.csv`](outputs/part_b_cell_table.csv) | Cluster and time-band analysis |
| [`outputs/part_b_band_table.csv`](outputs/part_b_band_table.csv) | Time-band analysis |
| [`outputs/part_b_category_table.csv`](outputs/part_b_category_table.csv) | Category analysis |
| [`outputs/part_b_cluster_table.csv`](outputs/part_b_cluster_table.csv) | Cluster analysis |

### Part C — Regression and Experiment Design

| File | Description |
|---|---|
| [`docs/part_c_findings.md`](docs/part_c_findings.md) | Regression findings and experiment design |
| [`outputs/part_c_results.txt`](outputs/part_c_results.txt) | Regression results and intervention estimates |
| [`outputs/part_c_regression.csv`](outputs/part_c_regression.csv) | Regression model coefficients |
| [`outputs/part_c_residual_by_cluster.csv`](outputs/part_c_residual_by_cluster.csv) | Residual analysis by cluster |

### Part D — Assistant and Verification

| File | Description |
|---|---|
| [`agent/agent_spec.md`](agent/agent_spec.md) | AI assistant specification |
| [`agent/grounding_pack.md`](agent/grounding_pack.md) | Grounding facts and guidelines |
| [`agent/baseline_run.md`](agent/baseline_run.md) | Baseline AI experiment |
| [`agent/run_1.md`](agent/run_1.md) | Guided AI experiment |
| [`agent/verification_log.md`](agent/verification_log.md) | Claim verification and evaluation |

### Part D — Chart Specification and Executive Decision

| File | Description |
|---|---|
| [`docs/chart_spec.md`](docs/chart_spec.md) | Chart specification |
| [`docs/executive_memo.md`](docs/executive_memo.md) | Executive decision memo |

---

## 10. AI Assistance Disclosure

### Analysis Code

Free versions of ChatGPT and Google Gemini assisted with Python coding, debugging and implementation across the following files:

- [`code/part_a.py`](code/part_a.py)
- [`code/part_b.py`](code/part_b.py)
- [`code/part_c.py`](code/part_c.py)

The supplied `generate_data.py` and `helpers.py` remain unchanged.

### Recorded AI Experiments

Both the baseline and guided experiments were conducted using free Google Gemini.

- **Baseline experiment:** Used the business question alone.
- **Guided experiment:** Used the agent specification and grounding pack before asking the same question.

### Additional Assistance

Free AI tools (ChatGPT and Google Gemini) assisted with drafting, editing, simplifying and reviewing written deliverables across Parts A–D, including:

- Agent specification
- Grounding pack
- Verification log
- Chart specification
- Executive memo
- README
- Reproducibility checks
- GitHub commits
