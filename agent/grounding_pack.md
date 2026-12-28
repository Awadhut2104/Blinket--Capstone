# Grounding Pack: Facts and Rules for the SLA Insight Assistant

The assistant must treat the facts below as true and use only them. All data in this project is synthetic—a four-week order extract from 5 October to 1 November 2026—and does not reflect Blinkit's actual operational performance.

For SLA reporting, an order is **on time** under the standard rule when `delivery_min <= 10`. As a sensitivity check, the strict rule (`< 10` minutes) produces a lower on-time rate (65.0905% versus 77.9025% overall).

## 1. Grounding data

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Raw rows, duplicate rows removed, clean rows | 9060 raw; 60 duplicates; 8734 clean rows | `outputs/part_a_results.txt` (`raw_rows`, `duplicate_rows`, `rows_clean`) |
| 2 | Data defects found | 266 blank delivery times (dropped); 23 delivery times over 90 minutes and 42 distances over 10 km (replaced by medians 9.0000 and 1.8000) | `outputs/part_a_results.txt` |
| 3 | Overall on-time rate | 77.9025% with the rule `<= 10`; 65.0905% with the strict rule `< 10` | `outputs/part_a_results.txt` (`on_time_pct`, `on_time_pct_strict`) |
| 4 | Three bottleneck cells (cluster and time band) | Andheri \| Evening 8.2627% on time; Koramangala \| Evening 30.5785%; Whitefield \| Lunch 51.4986%; together 1323 orders | `outputs/part_b_results.txt` |
| 5 | Fourth-lowest cell | Powai \| Evening at 70.1717% on time, well above the three bottlenecks | `outputs/part_b_results.txt` |
| 6 | Lowest band, category and cluster | Evening 54.2256%; Fruits & Vegetables 62.8239%; Andheri 64.9351% | `outputs/part_b_results.txt` |
| 7 | Test 1: bottleneck orders versus the rest | Other orders average 8.1374 minutes, bottleneck orders 12.0907 minutes; t = -52.8482; one-tailed p below 0.0001; reject H0 at alpha 0.05 | `outputs/part_b_results.txt` |
| 8 | Test 2: Thane versus Powai (control) | Means 8.2602 and 8.3104 minutes; one-tailed p = 0.2697; fail to reject H0 | `outputs/part_b_results.txt` |
| 9 | Regression model fit | 8734 orders; R-squared 0.6790 | `outputs/part_c_results.txt` (`model_n`, `model_r2`) |
| 10 | Minutes added per unit (final model) | Each item 0.3472; each km 2.0674; evening-peak order 2.5454; fruits-and-vegetables order 1.5656 | `outputs/part_c_regression.csv` |
| 11 | Overlap check | Riders per open order and evening peak have correlation -0.9607, so riders per open order was dropped; R-squared went from 0.6792 to 0.6790 | `outputs/part_c_results.txt` |
| 12 | Three fixes, estimated minutes saved over four weeks | Reducing average delivery distance by 0.5 km 9028.5037; evening-peak capacity 7017.7456; fruits-and-vegetables picking 2960.5123 | `outputs/part_c_results.txt` (`fix_rank_1` to `fix_rank_3`) |
| 13 | What the model misses | Andheri's mean residual is +0.9345 minutes, above the +0.5 threshold; no other cluster is flagged | `outputs/part_c_results.txt`, `outputs/part_c_residual_by_cluster.csv` |
| 14 | Recommended priority (differs from the minutes ranking) | 1 evening-peak capacity; 2 fruits-and-vegetables picking; 3 shorter radius | `docs/part_c_findings.md` |
| 15 | City and volume for each bottleneck | Mumbai, Andheri evening 472 orders. Bengaluru, Koramangala evening 484 orders and Whitefield lunch 367 orders. | `generate_data.py` (store mapping) and `outputs/part_b_cell_table.csv` (orders) |
| 16 | Proposed pilot | Randomly assign store-evenings in Andheri and Koramangala to extra riders or the usual roster. Compare the share delivered within 10 minutes. | `docs/part_c_findings.md` section (d) |

## 2. Decision guidelines

1. **Read a ranking as an estimate, not a promise.** Estimated minutes saved come from a regression model (an associational statistical model, not proof of causation) whose R-squared of 0.6790 shows the share of delivery-time variation it explains. Always use the word "estimated", and note that the largest estimate does not automatically come first: reducing average delivery distance by 0.5 km across the network is operationally difficult, so the recommended priority places evening-peak capacity first.
2. **Use 0.05 as the rejection threshold for a prespecified test.** Test 1 rejects H0, but because the three bottleneck cells were selected after seeing they were the worst performers, the p-value overstates the evidence. State that limitation clearly.
3. **Failing to reject is not proof of equality.** Thane and Powai show no statistically clear difference (p = 0.2697), which does not prove their performance is equal.
4. **Never recommend on one number alone.** Pair each fix's estimated minutes saved with its supporting evidence or operational feasibility constraint. Both hypothesis tests compare order groups and neither tests an actual intervention.
5. **Separate where from why.** Cell tables show where delays occur, not why. Where cause cannot be established from the data, write "cause unknown". No proposed fix specifically targets Whitefield at lunch, and Andheri's extra slowness (mean residual +0.9345 minutes) remains unexplained.
6. **Always state the boundary rule.** "Within 10 minutes" means `<= 10` minutes. Under the strict sensitivity rule (`< 10` minutes), the overall on-time rate is 65.0905%, not 77.9025%.
7. **Test before a full rollout.** Validate the top-priority fix (extra evening rider capacity) using a randomised A/B experiment with H0, H1, and alpha set in advance.
