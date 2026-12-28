# D2.3 Verification log

This review compares the Gemini reply in `agent/run_1.md` with the synthetic four-week results and instructions at commit `664740f`. All paths start at the repository root.

## Checks of the guided reply

| Claim | Source file and value checked | Verdict |
|---|---|---|
| Overall on-time delivery is 77.9025% under the inclusive rule and 65.0905% under the strict rule. | `outputs/part_a_results.txt` gives `on_time_pct = 77.9025` and `on_time_pct_strict = 65.0905`. Fact 3 in `agent/grounding_pack.md` defines the two rules as ≤ 10 and < 10 minutes. | supported |
| Mumbai, Andheri evening has 472 orders and 8.2627% on time. | `outputs/part_b_cell_table.csv` gives Andheri evening, 472, 8.2627. The store mapping in `generate_data.py` places Andheri in Mumbai. | supported |
| Bengaluru, Koramangala evening has 484 orders and 30.5785% on time. | `outputs/part_b_cell_table.csv` gives Koramangala evening, 484, 30.5785. The store mapping in `generate_data.py` places Koramangala in Bengaluru. | supported |
| Bengaluru, Whitefield lunch has 367 orders and 51.4986% on time. | `outputs/part_b_cell_table.csv` gives Whitefield lunch, 367, 51.4986. The store mapping in `generate_data.py` places Whitefield in Bengaluru. | supported |
| These are the three weakest cluster and time-band combinations. | `outputs/part_b_results.txt` lists the same three bottlenecks in order. The fourth-lowest is Powai evening at 70.1717%. | supported |
| Andheri has an unexplained +0.9345 minutes. | `outputs/part_c_residual_by_cluster.csv` gives Andheri, 0.9345. This is the mean residual across Andheri orders in all time bands. | supported |
| Evening and Fruits & Vegetables have on-time rates of 54.2256% and 62.8239%. | `outputs/part_b_results.txt` gives `lowest_band_on_time_pct = 54.2256` and `lowest_category_on_time_pct = 62.8239`. | supported |
| Extra evening capacity could save an estimated 7017.7456 minutes over four weeks. | `outputs/part_c_results.txt` gives `fix_rank_2 = evening_peak_capacity` and `fix_rank_2_minutes_saved = 7017.7456`. | supported |
| Better produce picking could save an estimated 2960.5123 minutes over four weeks. | `outputs/part_c_results.txt` gives `fix_rank_3 = fruits_veg_picking` and `fix_rank_3_minutes_saved = 2960.5123`. | supported |
| Cutting the radius by 0.5 km has the largest estimated saving at 9028.5037 minutes over four weeks. | `outputs/part_c_results.txt` gives `fix_rank_1 = shorter_radius_0_5km` and `fix_rank_1_minutes_saved = 9028.5037`. | supported |
| The operational order is evening capacity, produce picking, then a shorter radius. | `docs/part_c_findings.md` section (a) gives priorities 1, 2 and 3 in that order. Applying a 0.5 km reduction to every order is difficult. | supported |
| The proposed pilot compares extra riders with the usual roster in Andheri and Koramangala. | `docs/part_c_findings.md` section (d) specifies random assignment by store-evening, delivery within 10 minutes as the outcome and one-tailed alpha 0.05 set in advance. | supported |
| The lack of a lunch-specific fix explains why the Whitefield cause is unknown. | `docs/part_c_findings.md` section (a) and `agent/grounding_pack.md` guideline 5 establish two separate observations. Neither establishes that one explains the other. | unsupported |

## Defects and limitations

1. **Baseline, unsupported delay estimate.** The baseline attributes 4–6 minutes to gate and lift queues. The project reports total delivery times and has no separate measure of time spent at gates or lifts. The claim cannot be verified from these results.
2. **Baseline, unsupported intervention.** The baseline recommends lockers and predicts handover in under 60 seconds. The three scenarios in `outputs/part_c_results.txt` cover radius, evening capacity and picking. None measures locker handover time.
3. **Guided, Whitefield reasoning.** The reply links “cause unknown” to the absence of a lunch-specific fix. The cell table measures where delays occur. It cannot establish their cause. Whether a proposed fix covers lunch is a separate question.
4. **Guided, scope of the statistical warning.** Guideline 2 in `agent/grounding_pack.md` limits the selection warning to Test 1. The phrase “statistical test results” is too broad. Selecting the worst cells after seeing the data weakens the evidence from Test 1. This does not establish the same problem for the Thane–Powai control test.

## Check against the specification

The reply follows the five sections in `agent/agent_spec.md`, labels the sample as synthetic, gives estimates, explains feasibility and proposes a randomised pilot. The Andheri residual appears in the evening bullet and should be read as a cluster-wide result. The reply contains 249 whitespace-separated tokens with a letter or digit, including heading and list numbers, or 260 when counting standalone symbols too. The under-250 check depends on the counting method. The transcript preserves the original reply.

## Baseline versus guided comparison

The baseline suggested lockers and other operational changes without evidence from the four-week sample. With the specification and grounding pack, Gemini identified the three weakest groups, quoted the measured rates and ranked the fixes by feasibility as well as estimated savings. The guided reply still could not establish why Whitefield lunch orders were late or whether extra riders would improve delivery times without a trial.
