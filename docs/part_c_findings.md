# Part C Findings: Recommendation for the Regional Operations Director

All numbers come from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_c_results.txt` and the Part B and Part C tables in `outputs/`. Differences and sums show their arithmetic. The data is synthetic, and the minutes saved are model estimates over the four weeks of data, not guarantees.

## (a) The three fixes, in priority order

The final model (R² = 0.6790 on 8734 orders) sizes the three candidate fixes. The pure minutes-saved ranking is: shorter radius (9028.5037), evening-peak capacity (7017.7456), fruits-and-vegetables picking (2960.5123).

**My recommended priority differs from that ranking.**

| Priority | Fix | Estimated minutes saved | What it addresses |
|---|---|---|---|
| 1 | Evening-peak capacity (`evening_peak_capacity`) | 7017.7456 | Two of the three bottleneck patterns from Part B: Andheri \| Evening (on-time 8.2627) and Koramangala \| Evening (30.5785). Evening is also the lowest band at 54.2256. |
| 2 | Fruits-and-vegetables picking (`fruits_veg_picking`) | 2960.5123 | The lowest category, Fruits & Vegetables, at 62.8239 on-time. |
| 3 | Shorter radius of 0.5 km (`shorter_radius_0_5km`) | 9028.5037 | Delivery distance across all orders. |

**Why the order differs from the minutes ranking.** The shorter radius has the largest estimate, but it assumes that the average distance can be cut by 0.5 km for every one of the 8734 orders, which would probably mean changing store locations or delivery zones. That is slower and harder to do than adding evening riders or fixing a picking process. The two process fixes together save 7017.7456 + 2960.5123 = 9978.2579 minutes, which is more than the radius fix (9978.2579 - 9028.5037 = 949.7542 minutes more), and they can start sooner. The estimates are added on the assumption that the model's effects add up for each order.

**What none of the three fixes covers.** Whitefield \| Lunch (on-time 51.4986) is the third bottleneck, and it is a lunch-hour pattern, not an evening one. The evening fix does not address it, and the model has no variable for it. It needs its own follow-up (cause unknown).

## (b) Full model versus final model

In the full model, the coefficient on `riders_per_open_order` is +0.2662, which says more riders per open order goes with slower delivery. That makes no business sense. The reason is that riders per open order and `evening_peak` are almost the same signal: their correlation is -0.9607, far above the 0.70 limit. When two inputs overlap this much, the model cannot tell them apart, and one of them can get a wrong-looking coefficient.

Dropping riders per open order is reasonable for two reasons. It follows demand rather than being a lever that operations set directly, and it duplicates `evening_peak`. The cost is almost nothing: R² moves from 0.6792 to 0.6790, a drop of 0.0002. The evening-peak coefficient is 2.7852 in the full model and 2.5454 in the final model, and the final one is the one used to size the fixes. The correlation between `items` and `distance_km` is -0.0158, so those two do not overlap.

## (c) The flagged cluster and the limits of the model

Andheri is flagged: its mean residual is +0.9345 minutes, above the +0.5 threshold. This means that Andheri orders are on average about 0.93 minutes slower than the model predicts from items, distance, evening peak and category. Something specific to Andheri is missing from the model, which is a lurking variable (cause unknown). No other cluster is flagged; Koramangala is the next highest at 0.3145.

The model also leaves part of the variation unexplained: 1 - 0.6790 = 0.3210, so about 32% of the variation in delivery time is not explained. The model is therefore a guide for ranking fixes, not an exact forecast of savings.

## (d) How to test the first fix as a randomised A/B experiment

- **What is randomised:** the evening shifts of dark stores. Each store-evening (19:00 to 22:00) is randomly assigned either to receive extra rider capacity or to run as normal.
- **Control group:** store-evenings with the current rider roster. **Test group:** store-evenings with extra rider capacity added.
- **Metric:** the on-time rate (`on_time_pct`, orders delivered in 10 minutes or less). The mean delivery time and `on_time_pct_strict` are tracked as guardrails.
- **H0:** the on-time rate of the test group is less than or equal to that of the control group. **H1:** the on-time rate of the test group is higher than that of the control group.
- **Alpha:** 0.05, one-tailed, decided before the experiment starts. The run should cover enough evenings, in both Mumbai and Bengaluru, to include the Andheri and Koramangala stores.
- **Caveat:** the model's evening-peak coefficient of 2.5454 minutes is a correlation, not proof of cause. The delay may come from picking queues or something else that happens to occur in the evening, so extra riders may save fewer minutes than the 7017.7456 estimated. The experiment tests this directly, which is why it comes before a full rollout.
