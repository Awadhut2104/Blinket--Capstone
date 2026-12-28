# Blinkit SLA Analytics Capstone — Chart Specification (Part D3)

This specification defines the three charts and dashboard layout for Part D3 of the Blinkit SLA Analytics Capstone project. The analysis uses a synthetic four-week delivery dataset covering Mumbai and Bengaluru. Under the standard SLA definition, a delivery completed in 10 minutes or less (<= 10 minutes) counts as on time.

## Chart 1 — Heatmap: On-Time Delivery Rate by Cluster and Time Band

### Business Question
Which cluster and time band have the lowest on-time delivery percentage?

### Chart Type and Selection Rationale
- **Chart type:** Heatmap.
- **Why it is appropriate:** A heatmap displays values across two categorical dimensions at once, making it easy to spot low-performing cells across six clusters and four time bands.
- **Visualisation rule:** Matrix comparison across two categorical dimensions.

### Axes, Baseline, and Exaggeration Control
- **X-axis:** Time band (`Morning`, `Lunch`, `Afternoon`, `Evening`), ordered left to right.
- **Y-axis:** Cluster (`Andheri`, `Powai`, `Thane`, `Koramangala`, `Whitefield`, `HSR Layout`), ordered top to bottom.
- **Zero baseline requirement:** Categorical axes do not measure physical length or quantity, so they do not require a numerical zero baseline.
- **Preventing visual exaggeration:** The colour scale is fixed from `0%` to `100%` so that filtering or comparing subsets does not artificially widen small differences.
- **Lie factor relevance:** A lie factor above 1 indicates visual exaggeration. Keeping the colour scale fixed at 0%–100% prevents automatic rescaling from exaggerating small differences when filters are applied.

### Colour Usage and Accessibility
- **Hue vs. saturation/intensity:** A single-hue blue scale uses colour intensity (saturation) to represent ordered numerical magnitude, with darker blue indicating lower on-time rates and lighter blue indicating higher on-time rates.
- **Accessibility:** The single-hue blue palette avoids red-green colour distinctions and supports colour-blind readers. Each cell includes readable percentage labels with contrasting text.
- **Rainbow avoidance:** Rainbow colour scales are avoided because they lack a natural perceptual ordering.

### Source Data
Source: `outputs/part_b_cell_table.csv` (`on_time_pct`, %).

| Cluster | Morning | Lunch | Afternoon | Evening |
|---|---:|---:|---:|---:|
| Andheri | 91.9192 | 92.0424 | 91.7981 | 8.2627 |
| Powai | 92.0635 | 90.4762 | 90.2878 | 70.1717 |
| Thane | 89.9408 | 90.2375 | 91.7857 | 73.0088 |
| Koramangala | 92.4290 | 90.9320 | 92.6056 | 30.5785 |
| Whitefield | 91.4956 | 51.4986 | 91.0828 | 75.5294 |
| HSR Layout | 89.5425 | 91.4439 | 91.8239 | 72.0524 |

## Chart 2 — Scatter Plot: Order Volume vs. Average Delivery Time

### Business Question
Do busier periods also have longer average delivery times?

### Chart Type and Selection Rationale
- **Chart type:** Scatter plot.
- **Why it is appropriate:** A scatter plot maps each of the 24 cluster and time-band combinations as an individual point across two quantitative variables, revealing clusters, outliers, and reference thresholds.
- **Visualisation rule:** Relationship analysis between two quantitative variables.

### Axes, Baseline, and Exaggeration Control
- **X-axis:** Order volume (number of orders).
- **Y-axis:** Mean delivery time (minutes), with a dashed reference line at 10 minutes to mark the SLA threshold.
- **Zero baseline requirement:** Both axes start at zero (0 orders on the horizontal axis and 0 minutes on the vertical axis) to preserve spatial distances and keep scales fixed during filtering.
- **Preventing visual exaggeration:** Keeping both axes anchored at zero and locked during filtering prevents small shifts in volume or mean duration from appearing disproportionately large.
- **Lie factor relevance:** A lie factor above `1` indicates visual exaggeration. Anchoring both axes at zero helps prevent axis truncation from distorting perceived relationships.
- **Weakest-performing cells and causation:** The three weakest-performing cells (`Andheri` Evening, `Koramangala` Evening, and `Whitefield` Lunch) are directly labelled. A mean below 10 minutes can still hide late orders, and an observed relationship in this plot does not prove causation.

### Colour Usage and Accessibility
- **Hue and shape encoding:** Categories are distinguished using a colour-blind-friendly pairing of blue circles for Mumbai (`Andheri`, `Powai`, `Thane`) and orange triangles for Bengaluru (`Koramangala`, `Whitefield`, `HSR Layout`). City assignments come from `generate_data.py`.
- **Saturation/intensity:** Colour intensity is kept consistent across points rather than encoding a third ordered magnitude.
- **Rainbow avoidance:** Rainbow colour schemes are avoided in favour of distinct, accessible hue-and-shape pairings.

### Source Data
Source: `outputs/part_b_cell_table.csv`.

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

## Chart 3 — Horizontal Bar Chart: Estimated Minutes Saved by Operational Fix

### Business Question
Which operational scenario provides the largest estimated time savings?

### Chart Type and Selection Rationale
- **Chart type:** Horizontal bar chart.
- **Why it is appropriate:** Horizontal bars accommodate descriptive scenario labels cleanly and allow direct length comparisons across the three fixes in descending order of estimated minutes saved.
- **Visualisation rule:** Ranked magnitude comparison across discrete scenarios.

### Axes, Baseline, and Exaggeration Control
- **X-axis:** Estimated minutes saved over the four-week period (minutes).
- **Y-axis:** Operational scenario, ordered from largest to smallest estimated minutes saved.
- **Zero baseline requirement:** A zero baseline is required so bar lengths remain proportional to estimated time savings.
- **Preventing visual exaggeration:** Truncating the horizontal axis would exaggerate differences between scenarios.
- **Lie factor relevance:** A lie factor above `1` indicates exaggeration; starting at zero keeps visual ratios aligned with the reported estimates.
- **Savings vs. operational priority:** Estimated minutes saved is a modelling output and is distinct from operational priority. Priority values are printed as text so the distinction remains clear even without colour. The radius scenario assumes a 0.5 km reduction in average delivery distance across all orders.

### Colour Usage and Accessibility
- **Hue and saturation/intensity:** The existing colour scheme uses blue for the first proposed pilot and grey for the remaining bars, without relying on intensity gradients to encode magnitude.
- **Accessibility:** Text labels display the operational priority directly so colour is not the sole carrier of meaning.
- **Rainbow avoidance:** Rainbow palettes are not used.

### Source Data
Sources: `outputs/part_c_results.txt` for estimated minutes saved; `docs/part_c_findings.md` section (a) for operational priority.

| Scenario | Estimated minutes saved | Operational priority |
|---|---:|---:|
| Reduce average delivery distance by 0.5 km | 9028.5037 | 3 |
| Add evening capacity | 7017.7456 | 1 |
| Improve fruit and vegetable picking | 2960.5123 | 2 |

## Dashboard Layout

The dashboard uses a tiled layout with the heatmap and scatter plot placed side by side on top and the horizontal bar chart positioned below them. A city selector filters the two upper charts between Mumbai and Bengaluru, while clicking a heatmap row (cluster) or column (time band) acts as an interactive filter that updates the scatter plot to compare time bands within that cluster or clusters within that band. Selecting the evening band highlights the corresponding operational recommendation, whereas the horizontal bar chart always keeps all three scenarios visible under the label "Both cities, all four weeks" because the regression outputs do not provide cell-level savings and filtering those totals would mislead readers; clearing the selection restores the full unfiltered view.
