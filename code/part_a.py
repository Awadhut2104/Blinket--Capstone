import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


# ---------- Small tools used to clean the text ----------
def clean_cluster(text):
    t = text.strip().lower()          # remove spaces at the ends, make lowercase
    lookup = {
        "andheri": "Andheri", "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala", "kormangala": "Koramangala",
        "whitefield": "Whitefield", "white field": "Whitefield",
        "hsr": "HSR Layout", "hsr layout": "HSR Layout",
    }
    return lookup[t]


def clean_category(text):
    t = text.strip().lower()          # remove spaces, make lowercase
    t = t.replace(" and ", " & ")     # "and" becomes "&"
    return t.title()                  # capitalise Each Word


def indicator(condition):
    return int(condition)


def get_hour(ts):
    return int(ts[11:13])             # characters 11-12 of the timestamp text are the hour


def get_band(hour):
    if hour <= 10:
        return "Morning"              # hours 6 to 10
    elif hour <= 14:
        return "Lunch"                # hours 11 to 14
    elif hour <= 18:
        return "Afternoon"            # hours 15 to 18
    else:
        return "Evening"              # hours 19 to 22


# ---------- The whole Part A cleaning in one function ----------
# Parts B and C can import this function to get the clean table.
def clean_orders():
    df = load_csv("data/orders_raw.csv")
    r = {}                            # r collects the results, in order

    # Rule 1: duplicates
    r["raw_rows"] = len(df)
    df = drop_exact_duplicates(df)
    r["duplicate_rows"] = r["raw_rows"] - len(df)
    r["rows_after_dedupe"] = len(df)

    # Rule 2: count the problems (after dedupe, before fixing anything)
    r["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    r["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    r["impossible_distance"] = int((df["distance_km"] > 10).sum())
    r["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    r["distinct_category_spellings_before"] = count_distinct(df["category"])

    # Rule 3: standardise the text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    r["distinct_cluster_after"] = count_distinct(df["cluster"])
    r["distinct_category_after"] = count_distinct(df["category"])

    # Rule 4: replace impossible values (medians are worked out BEFORE replacing)
    r["median_valid_delivery"] = df.loc[df["delivery_min"] <= 90, "delivery_min"].median()
    r["median_valid_distance"] = df.loc[df["distance_km"] <= 10, "distance_km"].median()
    df.loc[df["delivery_min"] > 90, "delivery_min"] = r["median_valid_delivery"]
    df.loc[df["distance_km"] > 10, "distance_km"] = r["median_valid_distance"]

    # Rule 5: drop rows with a blank delivery time
    df = df.dropna(subset=["delivery_min"])
    r["rows_clean"] = len(df)

    # Rule 6: add helper columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(get_hour)
    df["band"] = df["order_hour"].map(get_band)
    df["on_time"] = (df["delivery_min"] <= 10).map(indicator)
    df["on_time_strict"] = (df["delivery_min"] < 10).map(indicator)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").map(indicator)
    df["evening_peak"] = (df["band"] == "Evening").map(indicator)

    # The remaining results
    r["distinct_order_dates"] = count_distinct(df["order_date"])
    r["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    r["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    r["on_time_pct"] = df["on_time"].mean() * 100
    r["on_time_pct_strict"] = df["on_time_strict"].mean() * 100
    r["mean_delivery_min"] = df["delivery_min"].mean()
    r["median_delivery_min"] = df["delivery_min"].median()
    r["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    r["evening_peak_orders"] = int(df["evening_peak"].sum())

    return df, r


# ---------- Only runs when you type: python3 code/part_a.py ----------
if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)

    # Fingerprint: check that the data is the reference data
    raw = load_csv("data/orders_raw.csv")
    fingerprint = [
        "orders_raw.csv rows = " + str(len(raw)),
        "sum of items = " + str(int(raw["items"].sum())),
        "sum of store_id = " + str(int(raw["store_id"].sum())),
    ]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")

    # Part A results
    df, results = clean_orders()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(key + " = " + fmt(value) + "\n")

    print("\n".join(fingerprint))
    print("---")
    for key, value in results.items():
        print(key + " = " + fmt(value))
