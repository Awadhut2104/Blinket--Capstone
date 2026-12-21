# Verification log — Blinkit delivery SLA

The checks below cover the answer to message 2 in `agent/run_1.md`. The evidence comes from the four-week synthetic sample. A supported estimate means the assistant reproduced the scenario correctly. Actual savings still need a trial.

## Guided claims checked against the repository

| Claim from Gemini | File and value checked | Verdict | Reason |
|---|---|---|---|
| Overall on-time rate of 77.9025%, or 65.0905% under the strict rule | `outputs/part_a_results.txt` • on_time_pct = 77.9025, on_time_pct_strict = 65.0905 | supported | The first measure includes deliveries at exactly ten minutes. The second excludes them. |
| Andheri evening in Mumbai, 8.2627% across 472 orders | `outputs/part_b_cell_table.csv` • Andheri / Evening, 472, 8.2627. `generate_data.py` maps Andheri to Mumbai. | supported | Both the rate and cell count match. |
| Koramangala evening in Bengaluru, 30.5785% across 484 orders | `outputs/part_b_cell_table.csv` • Koramangala / Evening, 484, 30.5785. `generate_data.py` maps Koramangala to Bengaluru. | supported | The percentage applies to evenings only. |
| Whitefield lunch in Bengaluru, 51.4986% across 367 orders | `outputs/part_b_cell_table.csv` • Whitefield / Lunch, 367, 51.4986. `generate_data.py` maps Whitefield to Bengaluru. | supported | The lunch period is correct. Part C section (a) identifies a gap in coverage here. |
| Andheri has a +0.9345 minute residual | `outputs/part_c_residual_by_cluster.csv` • Andheri = 0.9345 | supported | This is the mean across all Andheri orders. Its placement in the evening bullet could suggest a narrower scope. |
| Evening peak adds an estimated 2.5454 minutes and correlates with riders per open order at −0.9607 | `outputs/part_c_regression.csv` • evening_peak = 2.5454. `outputs/part_c_results.txt` • corr_riders_evening_peak = -0.9607 | supported | The correlation is between the two predictors. Extra riders may address only part of the evening delay. |
| Fruit and vegetable orders have a 62.8239% on-time rate and a 1.5656 minute model coefficient | `outputs/part_b_results.txt` • lowest_category = Fruits & Vegetables, lowest_category_on_time_pct = 62.8239. `outputs/part_c_regression.csv` • fruits_veg = 1.5656 | supported | The category rate and adjusted time difference describe different measures. |
| Each additional kilometre is associated with 2.0674 minutes | `outputs/part_c_regression.csv` • distance_km = 2.0674 | supported | The coefficient is in minutes per kilometre. |
| Estimated savings over four weeks are 7017.7456 minutes for capacity, 2960.5123 for picking and 9028.5037 for radius | `outputs/part_c_results.txt` • fix_rank_2_minutes_saved = 7017.7456, fix_rank_3_minutes_saved = 2960.5123, fix_rank_1_minutes_saved = 9028.5037 | supported | Each total matches its named scenario. These are separate estimates for the sample. |
| Capacity first, picking second and radius third | `docs/part_c_findings.md` section (a) • capacity, picking, radius | supported | The largest estimate assumes every order travels 0.5 km less. Feasibility changes the recommended order. |
| Final regression R² is 0.6790 | `outputs/part_c_results.txt` • model_r2 = 0.6790, full_model_r2 = 0.6792 | supported | Gemini used the final model. |
| The bottleneck test has p below 0.0001 and selection weakens the evidence | `outputs/part_b_results.txt` • test1_p_one_tail = 0.0000. `docs/part_b_findings.md` section (d) describes selection of the worst cells. | supported | The rounded output supports the bound. It does not establish an exact zero or prove a cause. |
| Randomise store-evenings in Andheri and Koramangala, compare extra riders with the usual roster and prespecify alpha of 0.05 | `docs/part_c_findings.md` section (d) • store-evening assignment, on-time rate, one-tailed alpha = 0.05 | supported | This is a proposed experiment. No pilot outcome has been observed. |

## Defects and corrections

1. **Baseline — unsupported timing claim.** Gemini says Mumbai gate checks and elevator queues “often consume 4–6 minutes”. The Andheri evening row in `outputs/part_b_cell_table.csv` reports 13.6377 minutes for the whole delivery. There is no split for gates or lifts. Report the total and record the cause as unknown. Collect arrival and handover timestamps before estimating building delays.
2. **Baseline — unsupported intervention.** Gemini proposes “top 2,500 high-velocity essentials” in stores “every 1.2–1.5 km”. The 2.0674 minutes per km in `outputs/part_c_regression.csv` describes delivery distance. It cannot establish a stocking threshold or optimal store spacing. Use the 0.5 km distance scenario from Part C and check coverage before changing boundaries.
3. **Guided — scope clarification.** The phrase “Andheri has an unexplained +0.9345 minutes residual” appears alongside the 472 evening orders. The residual table groups by cluster alone. For clarity, write “Across all time bands, Andheri deliveries averaged 0.9345 minutes longer than predicted.” The figure is supported, and the evening-only residual is unknown.

## Baseline versus guided

The baseline suggested lockers and new store layouts without evidence from the synthetic orders. The grounding pack moved the answer to named cluster and time combinations and explained why evening capacity takes priority despite the larger radius estimate. Neither reply establishes the cause of the delays or how much time additional riders would actually save.
