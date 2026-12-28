# Test extra evening riders in Andheri and Koramangala

**To: Regional Operations Director, Mumbai and Bengaluru**

## Problem

Please approve a trial of extra evening riders in Mumbai and Bengaluru. In a synthetic four-week dataset, 77.9025% of orders met the 10-minute delivery SLA. Performance dropped sharply in three segments: Andheri evenings (8.2627%), Koramangala evenings (30.5785%), and Whitefield lunch (51.4986%). An evening capacity trial targets the two weakest segments and tests whether extra riders improve on-time delivery.

## Challenge

Two data quality issues require caution. After removing 60 duplicate rows, 266 orders with missing delivery times were excluded. If delayed orders were more likely to lack timestamps, the reported on-time rate may be overstated.

Selecting the weakest segments before testing them on the same sample also makes the statistical evidence appear stronger than it is. In addition, Andheri deliveries averaged 0.9345 minutes longer than predicted across all time bands (cause unknown). These associations do not prove causation.

## Resolution

1. **Test additional evening rider capacity first.** Model-based estimates suggest removing the evening delay could save 7017.7456 minutes over four weeks. However, extra riders may provide limited improvement if picking queues cause most evening delays.
2. **Improve fruit and vegetable picking second.** Only 62.8239% of these orders arrived within 10 minutes. Estimated savings are 2960.5123 minutes over four weeks.
3. **Review delivery boundaries third.** Reducing average delivery distance by 0.5 km offers the largest estimated saving of 9028.5037 minutes over four weeks. It ranks third because boundary changes could exclude customers.

By 5 January 2027, the Regional Operations Manager should randomly assign store-evenings in Andheri and Koramangala to extra riders or the usual roster. Compare the percentage delivered within 10 minutes before expanding the trial. Investigate Whitefield lunch separately.
