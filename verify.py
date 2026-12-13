"""Reproduce the portfolio checks using the original Steam CSV and Python 3."""
import csv
import sys
from collections import Counter

with open(sys.argv[1] if len(sys.argv)>1 else "steam.csv", encoding="utf-8-sig", newline="") as source:
    games = list(csv.DictReader(source))

def summarize(label, rows):
    positive = sum(int(row["positive_ratings"]) for row in rows)
    negative = sum(int(row["negative_ratings"]) for row in rows)
    total = positive + negative
    rate = f"{positive/total:.2%}" if total else "undefined"
    print(f"{label}: {len(rows):,} titles, {positive:,} positive / {total:,} ratings ({rate})")

print("Distinct app IDs:", len({row["appid"] for row in games}))
dates = [row["release_date"] for row in games]
print("Release dates:", min(dates), "to", max(dates))
years = Counter(date[:4] for date in dates)
print("Most releases:", years.most_common(2))
summarize("All", games)
for tag in ["Indie", "Adventure", "RPG", "Early Access"]:
    group = [row for row in games if row["genres"].split(";")[0] == tag]
    summarize(tag, group)
    if tag == "Early Access":
        summarize("Free", [row for row in group if float(row["price"]) == 0])
        summarize("Paid", [row for row in group if float(row["price"]) > 0])
        print("Free titles:", [row["name"] for row in group if float(row["price"]) == 0])
