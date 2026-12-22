"""Print the exact values behind the README, charts and promotion claims.    python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
load = lambda n: list(csv.DictReader(open(D / n, encoding="utf-8")))
n = {int(r["year"]): r for r in load("nenana.csv")}
day = {y: int(r["day_of_year"]) for y, r in n.items()}
mean = lambda a, b: sum(day[y] for y in range(a, b + 1)) / (b - a + 1)
print(f"Nenana average day: 1917-1946 {mean(1917, 1946):.1f}, 1997-2026 {mean(1997, 2026):.1f}")
print("Nenana before 25 April (day 115):", [(y, n[y]["breakup_date"]) for y in day if day[y] < 115])
print("Nenana after 10 May (day 130): 1917-1946", [y for y in day if y <= 1946 and day[y] > 130], "since 1997", [y for y in day if y >= 1997 and day[y] > 130])
print("Nenana latest:", sorted((d, y) for y, d in day.items())[-3:], "2026:", n[2026]["breakup_date"])
for r in load("change-by-site.csv"):
    print(r["site"], r["average_date_1917_1946"], f"({r['years_1917_1946']} years)", "to", r["average_date_recent"], f"({r['years_recent']} years)", r["days_earlier"], "days earlier")
s = load("sites.csv")
print("sites", len(s), "| under 10 years", sum(int(r["years"]) < 10 for r in s), "| first year", min(int(r["first_year"]) for r in s))
d = next(r for r in s if r["site"] == "Yukon River at Dawson")
print("Dawson", d["first_year"], d["last_year"], d["years"], "years")
