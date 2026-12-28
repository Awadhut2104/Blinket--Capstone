# D2.3 Verification log

This log compares the guided Gemini reply in `agent/run_1.md` with the synthetic four-week results and instructions at commit `664740f`. All file paths start at the repository root.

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
| The operational order is evening capacity, produce picking, then a shorter radius. | `docs/part_c_findings.md` section (a) gives priorities 1, 2 and 3 in that order. Reducing average delivery distance by 0.5 km may require changes to delivery zones. | supported |
| The proposed pilot compares extra riders with the usual roster in Andheri and Koramangala. | `docs/part_c_findings.md` section (d) specifies random assignment by store-evening, delivery within 10 minutes as the outcome and one-tailed alpha 0.05 set in advance. | supported |
| The lack of a lunch-specific fix explains why the Whitefield cause is unknown. | `docs/part_c_findings.md` section (a) and `agent/grounding_pack.md` guideline 5 establish two separate observations. Neither establishes that one explains the other. | unsupported |

## Defects and limitations

1. **Baseline — unsupported delay estimate.** The baseline reply blames gate and lift queues for 4–6 minutes of delay. This project only reports total delivery times and does not measure gate or lift waits separately, so the claim cannot be verified.
2. **Baseline — unsupported locker and handover claim.** The baseline reply suggests lockers and predicts a handover in under 60 seconds. The three scenarios in `outputs/part_c_results.txt` cover radius, evening capacity and picking. None measures locker handover time.
3. **Guided — faulty Whitefield lunch reasoning.** The guided reply treats the lack of a lunch-specific fix as the reason the cause of Whitefield’s delays is unknown. The cell table shows where delays happen. It cannot tell us why. Whether a fix covers lunch is a separate question.
4. **Guided — overbroad selection warning.** Guideline 2 in `agent/grounding_pack.md` applies the selection warning only to Test 1. Picking the worst cells after seeing the data weakens the evidence from Test 1. It does not prove the same bias in the Thane–Powai control test.
5. **Guided — distance assumption.** The reply repeats the original pack’s wording about cutting the radius for every order. The formula in `code/part_c.py` uses a 0.5 km reduction in average delivery distance across all orders. Individual trips may vary. The current grounding pack clarifies this point. The recorded input and reply in `agent/run_1.md` preserve the original wording.

## Check against the specification

The guided reply covers the five sections in `agent/agent_spec.md`, notes the synthetic sample, reports estimates, discusses feasibility and proposes a randomised pilot. The Andheri residual appears under the evening bullet, even though it is a cluster-wide mean. Splitting the reply at spaces and line breaks gives 249 items containing a letter or digit, including heading and list numbers, or 260 if standalone symbols also count. For this review, the reply meets the assistant’s under-250-word target when a word must contain a letter or digit. Counting every whitespace-separated item would exceed the target. The transcript keeps the original reply.

## Baseline versus guided comparison

The baseline reply proposed lockers and other changes without support from the four-week sample. With the specification and grounding pack, the guided reply identified the three weakest groups, cited the measured rates and ranked fixes using both feasibility and estimated savings. It still could not explain why Whitefield lunch orders were late or establish whether extra riders would improve delivery times without a trial.
