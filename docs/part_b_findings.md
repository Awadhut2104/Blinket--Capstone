# Where the 10-minute promise breaks

The figures below come from `outputs/part_b_results.txt` and the four Part B tables in `outputs/`. This analysis uses a synthetic four-week delivery dataset covering Mumbai and Bengaluru.

## (a) The three bottleneck patterns

These three cluster and time-band combinations have the lowest shares of orders delivered within 10 minutes (`<= 10` minutes).

| Rank | Cluster and band | Orders | On-time rate (%) |
| --- | --- | --- | --- |
| 1 | Andheri \| Evening | 472 | 8.2627 |
| 2 | Koramangala \| Evening | 484 | 30.5785 |
| 3 | Whitefield \| Lunch | 367 | 51.4986 |

Together, these three cells contain 1323 clean orders (`bottleneck_orders`). The fourth-lowest cell is Powai | Evening at 70.1717%. It sits well above all three bottleneck cells: `70.1717 - 51.4986 = 18.6731` percentage points above the third, `70.1717 - 30.5785 = 39.5932` percentage points above the second, and `70.1717 - 8.2627 = 61.9090` percentage points above the first. Because of this wide gap, these three weakest-performing cells stand clearly apart from the remaining cells.

## (b) Lowest band, category and cluster, and what a cluster average hides

- Lowest time band: Evening, at 54.2256% on time.
- Lowest category: Fruits & Vegetables, at 62.8239% on time.
- Lowest cluster: Andheri, at 64.9351% on time.

Looking only at a cluster-level average would hide a serious problem inside a specific time band. Whitefield has an overall cluster on-time rate of 76.5722%, which is only `77.9025 - 76.5722 = 1.3303` percentage points below the overall on-time rate of 77.9025%. At the cluster level, Whitefield looks close to normal. However, Whitefield Lunch falls to 51.4986%, making it the third-worst cell overall. Strong performance in Whitefield's other time bands pulls up the cluster average and masks the lunch-hour drop.

## (c) Why `<= 10` and `< 10` give different rates

The standard SLA rule (`delivery_min <= 10`) counts deliveries taking exactly 10 minutes as on time and produces an on-time rate of 77.9025% (`on_time_pct`). The strict SLA rule (`delivery_min < 10`) excludes orders delivered in exactly 10 minutes and produces an on-time rate of 65.0905% (`on_time_pct_strict`). The difference of `77.9025 - 65.0905 = 12.8120` percentage points comes entirely from orders delivered in exactly 10 minutes.

## (d) Test 1: bottleneck orders versus the rest

This one-tailed Welch's t-test compares orders outside the three bottleneck cells with orders inside them.

- **H0:** The mean delivery time of orders outside the three bottleneck cells is greater than or equal to that of orders inside them.
- **H1:** The mean delivery time of orders outside the three bottleneck cells is less than that of orders inside them (orders outside the bottleneck cells are faster).
- **Alpha:** 0.05 (one-tailed).

**Result:** Orders outside the three bottleneck cells average 8.1374 minutes, while bottleneck orders average 12.0907 minutes, a difference of `12.0907 - 8.1374 = 3.9533` minutes. The test produces `t = -52.8482` with `df = 1676.2445`, and `test1_p_one_tail` prints as `0.0000`. A printed p-value of `0.0000` does not mean the actual p-value is zero. It means the p-value is smaller than 0.00005 when rounded to four decimal places. Because this is below 0.05, the decision is to reject H0.

**Type I error:** A Type I error would mean concluding that the three bottleneck cells are slower when the observed difference is actually due to random chance. For the business, operations would spend extra rider capacity on areas that were not truly the problem.

**Why the p-value overstates the evidence:** The three bottleneck cells were selected after examining the data because they already appeared to be the worst performers. Testing a post-selected group against the remaining orders is not a neutral comparison, because selected extremes look unusually large even by chance. As a result, the printed p-value overstates the statistical evidence.

## (e) Test 2: Thane versus Powai (control comparison)

This one-tailed Welch's t-test compares delivery times between Thane and Powai.

- **H0:** Thane's mean delivery time is greater than or equal to Powai's mean delivery time.
- **H1:** Thane's mean delivery time is less than Powai's mean delivery time.
- **Alpha:** 0.05 (one-tailed).

**Result:** Thane averages 8.2602 minutes and Powai averages 8.3104 minutes, a difference of `8.3104 - 8.2602 = 0.0502` minutes. The test produces `t = -0.6139` with `test2_p_one_tail = 0.2697`. Because 0.2697 is greater than 0.05, the decision is to fail to reject H0.

Failing to reject H0 does not prove that Thane and Powai have equal delivery performance. It only shows that this four-week sample does not provide enough evidence of a clear difference. A small real difference could still exist but be too small for four weeks of data to detect.

**Type II error:** A Type II error would mean failing to detect that Thane genuinely has a lower mean delivery time than Powai. As a result, operations could overlook a real performance gap and leave the issue unaddressed.

## (f) Where versus why

The cell averages and hypothesis tests identify where delivery delays occur, not why they occur. For example, differences in rider availability during evening shifts could possibly contribute to delays, but descriptive comparisons and hypothesis tests alone cannot establish the underlying cause of late deliveries.
