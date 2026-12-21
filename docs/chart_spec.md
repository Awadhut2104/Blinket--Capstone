# Where should operations intervene?

The four-week sample is synthetic. A delivery taking exactly 10 minutes counts as on time.

## 1. Which cluster and time band have the lowest on-time rate?

Use a heatmap to compare on-time percentages across two categorical dimensions. Time band runs left to right and cluster runs down the page. Neither axis measures length, so neither needs a numeric origin. Fix the colour scale at 0–100% so filtering cannot exaggerate small gaps. Use a single ordered scale with saturated dark blue for low rates and pale blue for high rates. Each cell shows its percentage with contrasting text. This single-hue scale avoids red–green distinctions.

Source — `outputs/part_b_cell_table.csv`, on_time_pct (%).

| Cluster | Morning | Lunch | Afternoon | Evening |
|---|---:|---:|---:|---:|
| Andheri | 91.9192 | 92.0424 | 91.7981 | 8.2627 |
| Powai | 92.0635 | 90.4762 | 90.2878 | 70.1717 |
| Thane | 89.9408 | 90.2375 | 91.7857 | 73.0088 |
| Koramangala | 92.4290 | 90.9320 | 92.6056 | 30.5785 |
| Whitefield | 91.4956 | 51.4986 | 91.0828 | 75.5294 |
| HSR Layout | 89.5425 | 91.4439 | 91.8239 | 72.0524 |

## 2. Do busier periods also have longer average delivery times?

Use a scatter plot to examine the relationship between volume and mean delivery time. One point represents a cluster and time band. The horizontal axis starts at zero orders and the vertical axis starts at zero minutes to keep distances in context. Keep these scales fixed when filtering. Label the three lowest-rate cells directly. Use a colour-blind-friendly pairing of blue circles for Mumbai (Andheri, Powai, Thane) and orange triangles for Bengaluru (Koramangala, Whitefield, HSR Layout). City assignments come from `generate_data.py`. A dashed line at 10 minutes locates the promise. A mean below that line can still hide late orders.

Source — `outputs/part_b_cell_table.csv`.

| Cluster | Band | Orders | Mean minutes |
|---|---|---:|---:|
| Andheri | Evening | 472 | 13.6377 |
| Koramangala | Evening | 484 | 11.8079 |
| Whitefield | Lunch | 367 | 10.4741 |
| Powai | Evening | 466 | 9.4871 |
| HSR Layout | Evening | 458 | 9.3166 |
| Thane | Evening | 452 | 9.2854 |
| Whitefield | Evening | 425 | 9.1506 |
| HSR Layout | Morning | 306 | 7.7614 |
| Thane | Morning | 338 | 7.7751 |
| Thane | Lunch | 379 | 7.8971 |
| Powai | Afternoon | 278 | 7.7266 |
| Powai | Lunch | 378 | 7.7169 |
| Koramangala | Lunch | 397 | 7.8942 |
| Whitefield | Afternoon | 314 | 7.7006 |
| HSR Layout | Lunch | 374 | 7.8824 |
| Whitefield | Morning | 341 | 7.7801 |
| Thane | Afternoon | 280 | 7.6821 |
| Andheri | Afternoon | 317 | 7.6877 |
| HSR Layout | Afternoon | 318 | 7.7327 |
| Andheri | Morning | 297 | 7.7576 |
| Andheri | Lunch | 377 | 7.7772 |
| Powai | Morning | 315 | 7.7968 |
| Koramangala | Morning | 317 | 7.6120 |
| Koramangala | Afternoon | 284 | 7.6268 |

## 3. Which scenario has the largest estimated time saving?

Use horizontal bars for a comparison of three scenarios. The vertical axis lists fixes in descending order of estimated savings. The horizontal axis measures total estimated minutes saved over four weeks. Start at zero so bar lengths are proportional to the estimates. Truncating the bars would exaggerate the differences and raise the lie factor above one. Use blue for the first proposed pilot and grey for the remaining bars. Print priority as text so colour is optional. The radius scenario assumes every order travels 0.5 km less.

Sources — `outputs/part_c_results.txt` for minutes and `docs/part_c_findings.md` section (a) for priority.

| Scenario | Estimated minutes saved | Operational priority |
|---|---:|---:|
| Reduce radius by 0.5 km | 9028.5037 | 3 |
| Add evening capacity | 7017.7456 | 1 |
| Improve fruit and vegetable picking | 2960.5123 | 2 |

## Dashboard layout

Tile the heatmap and scatter plot side by side above the scenario bars. Give readers a city selector for the two upper charts. Select a heatmap row to compare all time bands for one cluster in the scatter plot, or select a column to compare clusters within a band. Highlight the evening bar for an evening selection and keep all three bars visible with the label “Both cities, all four weeks”. The regression outputs provide no cell-level savings, so filtering those totals would mislead the reader. Clearing the selection restores all points.
