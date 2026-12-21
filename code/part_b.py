import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean_orders


# ---------- Build one summary table for one grouping column ----------
def make_table(df, key):
    table = pd.DataFrame({
        "orders": df.groupby(key)["on_time"].count(),
        "on_time_pct": df.groupby(key)["on_time"].mean() * 100,
        "mean_delivery_min": df.groupby(key)["delivery_min"].mean(),
    })
    return table.sort_values(by="on_time_pct", ascending=True)   # worst first


# ---------- Only runs when you type: python3 code/part_b.py ----------
if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = clean_orders()            # the clean table from Part A

    # A "cell" is a cluster and a band together, for example "Andheri | Evening"
    df["cell"] = df["cluster"] + " | " + df["band"]

    # ----- B.1: the four tables -----
    cell_table = make_table(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= 150]   # guard: at least 150 orders
    band_table = make_table(df, "band")
    category_table = make_table(df, "category")
    cluster_table = make_table(df, "cluster")

    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    # ----- Results, collected in order -----
    r = {}
    r["cells_with_150_or_more"] = len(cell_table)

    # The three bottleneck patterns = top 3 rows of the cell table
    for i in range(3):
        r["bottleneck_" + str(i + 1)] = cell_table.index[i]
        r["bottleneck_" + str(i + 1) + "_on_time_pct"] = cell_table["on_time_pct"].iloc[i]

    r["fourth_lowest_cell"] = cell_table.index[3]
    r["fourth_lowest_on_time_pct"] = cell_table["on_time_pct"].iloc[3]

    r["lowest_band"] = band_table.index[0]
    r["lowest_band_on_time_pct"] = band_table["on_time_pct"].iloc[0]
    r["lowest_category"] = category_table.index[0]
    r["lowest_category_on_time_pct"] = category_table["on_time_pct"].iloc[0]
    r["lowest_cluster"] = cluster_table.index[0]
    r["lowest_cluster_on_time_pct"] = cluster_table["on_time_pct"].iloc[0]

    in_bottleneck = (
        (df["cell"] == r["bottleneck_1"])
        | (df["cell"] == r["bottleneck_2"])
        | (df["cell"] == r["bottleneck_3"])
    )
    r["bottleneck_orders"] = int(in_bottleneck.sum())

    # ----- B.2: Test 1, bottleneck versus the rest -----
    a1 = df.loc[~in_bottleneck, "delivery_min"]
    b1 = df.loc[in_bottleneck, "delivery_min"]
    mean_a, mean_b, t, dof, p = welch_test(a1, b1)
    r["test1_mean_a"] = mean_a
    r["test1_mean_b"] = mean_b
    r["test1_t"] = t
    r["test1_df"] = dof
    r["test1_p_one_tail"] = p
    r["test1_reject_h0"] = bool(p < 0.05)

    # ----- B.2: Test 2, control comparison Thane versus Powai -----
    a2 = df.loc[df["cluster"] == "Thane", "delivery_min"]
    b2 = df.loc[df["cluster"] == "Powai", "delivery_min"]
    mean_a, mean_b, t, dof, p = welch_test(a2, b2)
    r["test2_mean_a"] = mean_a
    r["test2_mean_b"] = mean_b
    r["test2_t"] = t
    r["test2_df"] = dof
    r["test2_p_one_tail"] = p
    r["test2_reject_h0"] = bool(p < 0.05)

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in r.items():
            f.write(key + " = " + fmt(value) + "\n")

    for key, value in r.items():
        print(key + " = " + fmt(value))
