# Part C Findings: Recommendation for the Regional Operations Director

All numbers come from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_c_results.txt` and the Part B and Part C tables in `outputs/`. Differences and sums show their arithmetic. The data is synthetic, and the minutes saved are model estimates over the four weeks of data, not guarantees.

## (a) The three fixes, in priority order

The final model (R² = 0.6790 on 8734 orders) sizes the three candidate fixes. The pure minutes-saved ranking is: shorter radius (9028.5037), evening-peak capacity (7017.7456), fruits-and-vegetables picking (2960.5123).

**My recommended priority differs from that ranking.**

| Priority | Fix | Estimated minutes saved | What it addresses |
|---|---|---|---|
| 1 | Evening-peak capacity (`evening_peak_capacity`) | 7017.7456 | Two of the three bottleneck patterns from Part B: Andheri \| Evening (on-time 8.2627%) and Koramangala \| Evening (30.5785%). Evening is also the lowest band at 54.2256%. |
| 2 | Fruits-and-vegetables picking (`fruits_veg_picking`) | 2960.5123 | The lowest category, Fruits & Vegetables, at 62.8239% on time. |
| 3 | Reduce average delivery distance by 0.5 km (`shorter_radius_0_5km`) | 9028.5037 | Delivery distance across all orders. |

**Why the order differs from the minutes ranking.** The shorter radius has the largest estimate, but it assumes that average delivery distance falls by 0.5 km across 8734 orders. Individual trips can change by different amounts. Achieving this reduction may require new store locations or delivery zones. That is slower and harder to do than adding evening riders or fixing a picking process. The two process fixes together could save an estimated 7017.7456 + 2960.5123 = 9978.2579 minutes, which is more than the radius fix (9978.2579 - 9028.5037 = 949.7542 minutes more), and they can start sooner. The estimates are added on the assumption that the model's effects add up for each order.

**Whitefield at lunch.** Only 51.4986% of orders met the SLA in this third-ranked bottleneck. The generator adds a queue delay to simulate this pattern. The observed order data cannot establish an operational cause. The model has no Whitefield lunch indicator, and the evening rider trial does not cover lunch. Investigate this segment separately.

## (b) Full model versus final model

In the full model, the coefficient on `riders_per_open_order` is +0.2662. Taken at face value, this suggests that more riders per open order are associated with slower delivery. However, the correlation between `riders_per_open_order` and `evening_peak` is -0.9607. Its absolute value, 0.9607, exceeds the 0.70 threshold. This overlap makes it difficult to separate the two associations and may explain the unexpected sign.

Dropping riders per open order is reasonable for two reasons. It follows demand rather than being a lever that operations set directly, and it duplicates `evening_peak`. The cost is almost nothing: R² moves from 0.6792 to 0.6790, a drop of 0.0002. The evening-peak coefficient is 2.7852 in the full model and 2.5454 in the final model, and the final one is the one used to size the fixes. The correlation between `items` and `distance_km` is -0.0158, indicating very little linear association between these two variables. This does not establish that they are completely independent.

## (c) The flagged cluster and the limits of the model

Andheri is the only cluster whose mean residual exceeds the +0.5 minute threshold. Its mean residual of +0.9345 minutes means deliveries took 0.9345 minutes longer on average than the model predicted from item count, distance, evening peak and category. The model leaves this gap unexplained (cause unknown). Koramangala has the next highest mean residual at +0.3145 minutes.

The unexplained share of variation in delivery time is 1 − 0.6790 = 0.3210. Use the model to rank fixes for testing. Actual savings may differ from the estimates.

## (d) How to test the first fix as a randomised A/B experiment

- **What is randomised:** the evening shifts of dark stores. Each store-evening (19:00 up to, but excluding, 23:00, covering hours 19–22) is randomly assigned either to receive extra rider capacity or to run as normal.
- **Control group:** store-evenings with the current rider roster. **Test group:** store-evenings with extra rider capacity added.
- **Metric:** the on-time rate (`on_time_pct`, orders delivered in 10 minutes or less). The mean delivery time and `on_time_pct_strict` are tracked as guardrails.
- **H0:** the on-time rate of the test group is less than or equal to that of the control group. **H1:** the on-time rate of the test group is higher than that of the control group.
- **Alpha:** 0.05, one-tailed, decided before the experiment starts. The run should cover enough evenings, in both Mumbai and Bengaluru, to include the Andheri and Koramangala stores.
- **Caveat:** The evening-peak regression coefficient of 2.5454 minutes represents an estimated statistical association and does not establish causation. The delay may come from picking queues or something else that happens to occur in the evening, so extra riders may save fewer minutes than the 7017.7456 estimated. The experiment tests this directly, which is why it comes before a full rollout.
