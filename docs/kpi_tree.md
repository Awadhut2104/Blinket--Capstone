# On-time delivery KPI tree

All values come from `outputs/part_a_results.txt` using a synthetic four-week delivery dataset covering Mumbai and Bengaluru. Shares are fractional shares of orders, delivery rates are percentages, differences between rates are in percentage points, delivery times are in minutes, and daily volume is in orders per day.

## North Star

| Metric | Formula or column | Value | Owning team |
| --- | --- | --- | --- |
| On-time delivery rate (on_time_pct) | `mean(on_time) × 100` for `delivery_min <= 10` (orders delivered in exactly 10 minutes count as on time) | 77.9025% | Regional Operations Director |

## Influencing metrics

The two order shares describe demand mix. The owners below manage rider coverage and picking capacity in response to that mix. Demand Planning uses daily volume to forecast workload. Each team can track delivery performance separately from changes in demand.

| Metric | Formula or column | Value | Owning team | How it moves the North Star |
| --- | --- | --- | --- | --- |
| Evening-peak share of orders | `evening_peak_orders / rows_clean = 2757 / 8734` | 0.3157 | Rider Fleet Planning Manager | If evening-peak orders have a lower on-time rate than other orders, a higher evening-peak share can reduce the overall rate. Test extra rider coverage during that band. |
| Fruits-and-vegetables share of orders | `fruits_veg_orders / rows_clean = 1891 / 8734` | 0.2165 | Fresh Category Manager | If fruits-and-vegetables orders require extra picking time, a larger share can lower the overall on-time rate. Test a faster picking process for this category. |
| Mean delivery time (minutes) | `mean_delivery_min` | 8.7362 | Dark Store Operations Manager | Lowering average delivery time can help increase the percentage of orders delivered within 10 minutes, though a lower average does not automatically guarantee a higher on-time rate. |
| Daily order volume | `rows_clean / distinct_order_dates = 8734 / 28` | 311.9286 | Demand Planning Manager | Higher daily order volume increases workload on stores and riders, which can slow deliveries and lower the on-time rate if operational capacity does not rise to match demand. |

## Guardrails

| Guardrail | Formula or column | Current value | Owning team | How pushing the North Star could damage it |
| --- | --- | --- | --- | --- |
| Strict on-time rate (on_time_pct_strict) | `mean(on_time_strict) × 100` for `delivery_min < 10` | 65.0905% | Customer Experience Manager | Bringing previously late orders down to exactly 10 minutes can improve the standard on-time rate without improving the strict rate, potentially widening the current gap of 12.8120 percentage points (77.9025 - 65.0905 = 12.8120). |
| Median delivery time (minutes) | `median_delivery_min` | 9.0000 | Last-Mile Delivery Manager | Prioritising orders close to the 10-minute SLA threshold can lift the headline on-time rate while lengthening the typical customer's delivery time. |
| Blank delivery-time share | `blank_delivery_min / rows_after_dedupe = 266 / 9000` | 0.0296 | Data Engineering Lead | Missing delivery-time records are excluded from the rate calculation, so if delayed orders are more likely to go unrecorded, the reported on-time rate rises artificially without any real service improvement. |

## Interpretation

This KPI tree is descriptive—summarising what happened during four weeks of synthetic orders—whereas Part C adds regression analysis to estimate statistical associations and rank operational interventions for testing without establishing causation.
