import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, ols_report
from part_a import clean_orders


# Predicts the delivery time of one order from the final model's coefficients
def predict_row(row, coef, predictors):
    p = coef["intercept"]
    for name in predictors:
        p = p + coef[name] * row[name]
    return p


# ---------- Only runs when you type: python3 code/part_c.py ----------
if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, part_a = clean_orders()       # clean table and Part A results
    r = {}                            # r collects the Part C results, in order

    # ----- C.1 step 1: check the predictors for overlap -----
    predictors = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
    corr = df[predictors].corr()
    r["corr_riders_evening_peak"] = corr.loc["riders_per_open_order", "evening_peak"]
    r["corr_items_distance"] = corr.loc["items", "distance_km"]

    # ----- C.1 step 2: full model, all five predictors -----
    table_full, r2_full, n_full = ols_report(df[predictors], df["delivery_min"])
    r["full_model_r2"] = r2_full
    r["full_model_coef_evening_peak"] = table_full.loc["evening_peak", "coef"]
    r["full_model_coef_riders"] = table_full.loc["riders_per_open_order", "coef"]

    # ----- C.1 step 3: final model, riders dropped -----
    final_predictors = ["items", "distance_km", "evening_peak", "fruits_veg"]
    table_final, r2_final, n_final = ols_report(df[final_predictors], df["delivery_min"])
    table_final.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")

    r["model_n"] = n_final
    r["model_r2"] = r2_final
    for term in ["intercept"] + final_predictors:
        r["coef_" + term] = table_final.loc[term, "coef"]
        r["p_" + term] = table_final.loc[term, "p_value"]

    # ----- C.2: size the three fixes (minutes saved over the four weeks) -----
    coef = table_final["coef"]
    fixes = {
        "evening_peak_capacity": coef["evening_peak"] * part_a["evening_peak_orders"],
        "fruits_veg_picking": coef["fruits_veg"] * part_a["fruits_veg_orders"],
        "shorter_radius_0_5km": coef["distance_km"] * 0.5 * n_final,
    }
    ranked = sorted(fixes, key=fixes.get, reverse=True)
    for i in range(3):
        r["fix_rank_" + str(i + 1)] = ranked[i]
        r["fix_rank_" + str(i + 1) + "_minutes_saved"] = fixes[ranked[i]]

    # ----- C.2: what the model misses (residuals) -----
    def predict_delivery(row):
        return predict_row(row, coef, final_predictors)

    df["prediction"] = df.apply(predict_delivery, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    residual_by_cluster = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    residual_by_cluster.to_csv("outputs/part_c_residual_by_cluster.csv",
                               index_label="cluster", header=["residual"], float_format="%.4f")

    flagged = sorted(residual_by_cluster[residual_by_cluster > 0.5].index)
    r["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    r["top_residual_cluster"] = residual_by_cluster.index[0]
    r["top_residual_cluster_mean"] = residual_by_cluster.iloc[0]

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in r.items():
            f.write(key + " = " + fmt(value) + "\n")

    for key, value in r.items():
        print(key + " = " + fmt(value))
