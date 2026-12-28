# Blinkit delivery SLA diagnostic

**Decision for Mumbai and Bengaluru — test evening rider capacity first.** Across 8734 clean orders, 77.9025% arrived within 10 minutes. That average hides two evening bottlenecks and a separate lunchtime problem. The four weeks of orders are synthetic. These findings describe the capstone scenario only.

| City | Cluster | Time band | Orders | Delivered within 10 minutes |
|---|---|---|---:|---:|
| Mumbai | Andheri | Evening | 472 | 8.2627% |
| Bengaluru | Koramangala | Evening | 484 | 30.5785% |
| Bengaluru | Whitefield | Lunch | 367 | 51.4986% |

Sources are `outputs/part_a_results.txt`, `outputs/part_b_cell_table.csv` and the store mapping in `generate_data.py`. The three groups contain 1323 orders according to `outputs/part_b_results.txt`. Selecting the weakest groups before testing them exaggerates the evidence for a difference.

## What to test first

| Priority | Intervention | Estimated minutes saved over four weeks | Decision rationale |
|---:|---|---:|---|
| 1 | Trial additional evening riders | 7017.7456 | Randomly assign store-evenings in Andheri and Koramangala to extra riders or the usual roster and compare on-time rates. |
| 2 | Improve fruit and vegetable picking | 2960.5123 | This category has the lowest on-time rate at 62.8239%. Measure picking time to test the explanation. |
| 3 | Assess a 0.5 km reduction in average delivery distance | 9028.5037 | The largest estimate depends on a network-wide distance reduction. Check how many customers would lose coverage. |

The estimates in `outputs/part_c_results.txt` describe separate model scenarios. The priority order in `docs/part_c_findings.md` also considers feasibility. Regression cannot prove how much delay extra riders would prevent. Investigate Whitefield lunch separately, cause unknown.

## Reproduce the analysis

Use Python 3.12 with the pinned versions in `requirements.txt`. Run the following commands in order from the repository root, where `helpers.py` is located. On Windows, use `python` in place of `python3` if that is the name of your Python 3 interpreter.

```sh
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The generator writes `data/orders_raw.csv` locally. Keep the generated `data/` directory out of Git. Part A writes the fingerprint and cleaning results. Parts B and C each import `clean_orders()` from Part A and rebuild the same sample. The scripts recreate the text and CSV files in `outputs/`. Written findings and chat transcripts stay separate.

The reproduction check used Python 3.12.16, pandas 2.2.3, NumPy 2.3.5 and SciPy 1.17.0. Starting without generated data or outputs, the run reproduced all ten committed output files byte for byte.

### Raw data fingerprint

Compare the three lines printed by Part A with `outputs/fingerprint.txt` before interpreting the results.

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

### Why the cleaning rules run in this order

1. **Exact duplicates.** Counting and removing 60 repeated rows from 9060 raw rows while keeping the first occurrence preserves order and stops duplicate demand from affecting metrics.
2. **Defect counts.** Counting missing times, impossible values and distinct raw spellings on the 9000 remaining rows before any correction keeps an audit trail without double-counting defects.
3. **Text standardisation.** Trimming spaces, mapping cluster aliases and standardising category case and conjunctions keeps equivalent labels together across 6 clusters and 5 categories.
4. **Impossible values.** To limit the effect of typing errors, the script calculated both valid-column medians on the deduplicated rows before either replacement, then replaced 23 delivery times above 90 minutes with 9.0000 minutes and 42 distances above 10 km with 1.8000 km.
5. **Missing delivery times.** Excluding 266 blanks leaves 8734 observed outcomes and avoids inventing delivery times that could bias the on-time rate.
6. **Derived fields.** A shared date, hour, time band, pair of SLA indicators and category and evening flags keep definitions consistent across group comparisons and regression.

Morning covers hours 06–10, lunch 11–14, afternoon 15–18 and evening 19–22, including both endpoints. The primary rule counts deliveries at exactly 10 minutes as on time (`<= 10` minutes). The strict rule excludes them (`< 10` minutes), lowering the rate to 65.0905%. The gap is 77.9025 − 65.0905 = 12.8120 percentage points.

## Where to find the evidence

| Part | Files |
|---|---|
| A · Definitions and cleaning | `docs/kpi_tree.md`, `docs/data_dictionary.md`, `outputs/fingerprint.txt`, `outputs/part_a_results.txt` |
| B · Bottlenecks and one-tailed Welch tests | `docs/part_b_findings.md`, `outputs/part_b_results.txt`, `outputs/part_b_cell_table.csv`, `outputs/part_b_band_table.csv`, `outputs/part_b_category_table.csv`, `outputs/part_b_cluster_table.csv` |
| C · Regression and pilot design | `docs/part_c_findings.md`, `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, `outputs/part_c_residual_by_cluster.csv` |
| D · Assistant and verification | `agent/agent_spec.md`, `agent/grounding_pack.md`, `agent/baseline_run.md`, `agent/run_1.md`, `agent/verification_log.md` |
| D · Operations decision | `docs/chart_spec.md`, `docs/executive_memo.md` |

## AI assistance disclosure

- **Analysis code.** ChatGPT and Google Gemini assisted with Python coding for Parts A–C. Scripts cover cleaning and metrics in `code/part_a.py`, group comparisons and tests in `code/part_b.py`, and modelling and scenario estimates in `code/part_c.py`. ChatGPT Plus also helped align analysis code with requested pandas conventions, format the Part A and B tables and pin tested package versions. The supplied `generate_data.py` and `helpers.py` were preserved unchanged.
- **Recorded chat runs.** Both the baseline and guided conversations used the free tier of Google Gemini. The baseline used the question alone. The guided conversation supplied `agent/agent_spec.md` and `agent/grounding_pack.md` before repeating the question.
- **Additional assistance.** ChatGPT Plus helped revise `agent/agent_spec.md` and `agent/grounding_pack.md`, assemble transcripts, check claims against outputs, draft `agent/verification_log.md`, `docs/chart_spec.md`, `docs/executive_memo.md` and this `README.md`, rerun the analysis and commit files to GitHub. It also helped review and correct `docs/kpi_tree.md`, `docs/data_dictionary.md`, `docs/part_b_findings.md` and `docs/part_c_findings.md`. Free Gemini helped simplify and revise several project documents, including this `README.md`. The paid assistance extended beyond the two recorded free Gemini conversations.
