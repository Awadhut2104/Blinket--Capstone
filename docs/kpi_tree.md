# On-time delivery KPI tree

All values come from `outputs/part_a_results.txt`. Shares are fractions of orders. Delivery rates are percentages.

## North Star

| Metric | Formula or column | Value | Owning team |
| --- | --- | --- | --- |
| On-time delivery rate (on_time_pct) | `mean(on_time) × 100` for `delivery_min <= 10` | 77.9025% | Regional Operations Director |

## Influencing metrics

| Metric | Formula or column | Value | Owning team | How it moves the North Star |
| --- | --- | --- | --- | --- |
| Evening-peak share of orders | evening_peak_orders / rows_clean = 2757 / 8734 | 0.3157 | Rider Fleet Planning Manager | If evening-peak orders are slower, a larger share of them pulls the on-time rate down, so better rider cover in the evening is a lever. |
| Fruits-and-vegetables share of orders | fruits_veg_orders / rows_clean = 1891 / 8734 | 0.2165 | Fresh Category Manager | If this category takes longer to pick, a larger share lowers the on-time rate, so a faster picking process is a lever. |
| Mean delivery time (minutes) | mean_delivery_min | 8.7362 | Dark Store Operations Manager | A lower mean delivery time usually means more orders finish within 10 minutes, so it moves the on-time rate in the opposite direction. |
| Daily order volume | rows_clean / distinct_order_dates = 8734 / 28 | 311.9286 | Demand Planning Manager | Higher daily volume loads stores and riders, which can slow deliveries and lower the on-time rate if capacity does not grow with it. |

## Guardrails

| Guardrail | Formula or column | Current value | Owning team | How pushing the North Star could damage it |
| --- | --- | --- | --- | --- |
| Strict on-time rate (on_time_pct_strict) | `mean(on_time_strict) × 100` for `delivery_min < 10` | 65.0905% | Customer Experience Manager | A team could push orders to land at exactly 10 minutes, which lifts the North Star but not the strict rate, so the gap (77.9025 - 65.0905 = 12.8120) would hide a weaker promise. |
| Median delivery time (minutes) | median_delivery_min | 9.0000 | Last-Mile Delivery Manager | Diverting riders to orders near the threshold could raise the on-time rate while increasing the typical delivery time. |
| Blank delivery-time share | blank_delivery_min / rows_after_dedupe = 266 / 9000 | 0.0296 | Data Engineering Lead | Orders with no recorded delivery time are dropped from the rate, so if slow orders go unrecorded the North Star rises without any real improvement. |

## Interpretation

The tree is descriptive. It summarises four weeks of synthetic orders. Part C adds a regression to estimate associations and ranks interventions for testing.
