Part B Findings: Where the 10-Minute Promise Breaks

All numbers come from outputs/part_b_results.txt and the four Part B tables in outputs/. Differences show their arithmetic. The data is synthetic.

(a) The three bottleneck patterns

The three cells with the lowest on-time rate (on_time_pct, orders delivered in 10 minutes or less) are:

Rank	Cell	Orders	on_time_pct
1	Andheri | Evening	472	8.2627
2	Koramangala | Evening	484	30.5785
3	Whitefield | Lunch	367	51.4986

Together they hold 1323 clean orders (bottleneck_orders). The fourth-lowest cell is Powai | Evening at 70.1717. It sits well above the three bottlenecks: 70.1717 - 51.4986 = 18.6731 points above the third, 70.1717 - 30.5785 = 39.5932 above the second, and 70.1717 - 8.2627 = 61.9090 above the first. The three bottlenecks therefore stand clearly apart from the rest.

(b) Lowest band, category and cluster, and what a cluster average hides
Lowest band: Evening, at 54.2256 on-time.
Lowest category: Fruits & Vegetables, at 62.8239 on-time.
Lowest cluster: Andheri, at 64.9351 on-time.

A cluster-level average alone would have hidden a pattern. Whitefield has a cluster on-time rate of 76.5722, only 1.3303 points below the overall 77.9025 (77.9025 - 76.5722), so it looks close to normal. Yet its Lunch cell is at 51.4986, the third-worst cell of all. The cluster average hides the lunch-hour problem because Whitefield's other bands are much better.

(c) The boundary note: <= 10 versus < 10

on_time_pct counts an order that takes exactly 10 minutes as on time (77.9025). on_time_pct_strict does not (65.0905). The gap is 77.9025 - 65.0905 = 12.8120 percentage points of orders, which are the orders that took exactly 10 minutes. "Within 10 minutes" must therefore be written down as <= 10 or < 10, because the same data gives a headline of about 78% under one reading and about 65% under the other.

(d) Test 1: bottleneck orders versus the rest
H0: the mean delivery time of the orders outside the three bottleneck cells is greater than or equal to that of the orders inside them.
H1: the mean delivery time of the orders outside the three bottleneck cells is less than that of the orders inside them (the other orders are faster).
Alpha: 0.05, one-tailed.
Result: the other orders average 8.1374 minutes and the bottleneck orders 12.0907 minutes, a gap of 12.0907 - 8.1374 = 3.9533 minutes. The test gives t = -52.8482 with df = 1676.2445, and test1_p_one_tail prints as 0.0000, which means it is smaller than 0.00005. This is below 0.05, so the decision is to reject H0.
Type I error: it would mean concluding that the three cells are slower when the gap is really just chance. In this business, operations would spend rider capacity on cells that were not actually the problem.
Why the p-value overstates the evidence: the three cells were picked because they already looked the worst, so comparing them with the rest is not a fair coin-toss test. A selected group will tend to look extreme even by chance, so the real evidence is weaker than the tiny p-value suggests.
(e) Test 2: Thane versus Powai (control comparison)
H0: Thane's mean delivery time is greater than or equal to Powai's. H1: Thane's mean is less than Powai's. Alpha is 0.05.
Result: Thane averages 8.2602 minutes and Powai 8.3104, a gap of 8.3104 - 8.2602 = 0.0502 minutes. The test gives t = -0.6139 with test2_p_one_tail = 0.2697. This is above 0.05, so the decision is to fail to reject H0.
Failing to reject H0 is not proof that Thane and Powai are equal. It only means that this sample does not show a clear difference. A small real difference could exist and be too small for four weeks of data to detect.
Type II error: it would mean missing a real difference, for example concluding that Thane and Powai perform the same when one of them is truly slower, so a real problem would go unfixed.
(f) Where versus why

A cell-level pattern shows where the promise breaks but not why, because these are correlations, not causes. A possible lurking variable is rider availability in the evening peak: if fewer riders are online at those hours, it could explain the slow evening cells without the cluster itself being the cause. Part C looks at what drives delivery time, but cause is still unknown from this data alone.
