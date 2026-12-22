"""Build data/*.csv from archive/breakupData.json (NWS Alaska-Pacific River Forecast Center).
    python3 scripts/build.py        (standard library only)

breakup-dates.csv: one row per river site and year. sites.csv: one row per site. nenana.csv: the Tanana River
at Nenana with a 30-year average. change-by-site.csv: average break-up date in 1917-1946 and in the latest
30 years, for every site with a date in at least 20 years of both.
Averages use the day of a 365-day year, so 1 May is day 121 in leap years too.
Left out: lakes and the sea, dates whose year doesn't match the year they are filed under, and dates in
September to January, which are notes on ice that never formed. Stops if a field is missing, too many dates
are left out, Nenana has a gap, or a site drops out.
"""
import csv, datetime, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
NENANA, EARLY, SPAN, ENOUGH = "382", (1917, 1946), 30, 20
NOT_RIVER = re.compile(r"\b(Lakes?|Bay|Sea|Sound|Inlet|Ocean|Harbor|Lagoon|Port \w+|Arm|Cove)\b")
FULL_NAME = {"Mosquito": "Mosquito Fork", "Porcupine": "Porcupine River", "Keggatmiut Riv (Kun)": "Keggatmiut River (Kun)"}


def stop(msg):
    raise SystemExit(f"build: {msg}")


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def common_day(d):
    """Day of the year, counted in a 365-day year."""
    return datetime.date(2001, d.month, min(d.day, 28) if d.month == 2 else d.day).timetuple().tm_yday


def as_date(day):
    """Calendar date of an average day of the year, such as '30 April'."""
    d = datetime.date(2001, 1, 1) + datetime.timedelta(days=round(day) - 1)
    return f"{d.day} {d:%B}"


def mean(values):
    return sum(values) / len(values)


raw = json.loads((ROOT / "archive" / "breakupData.json").read_text(encoding="utf-8"))
sites, dates, skipped = {}, {}, {"wrong year": [], "not spring": []}
for sid, s in raw.items():
    if set(s) - {"hdata"} != {"name", "river", "location", "data"}:
        stop(f"site {sid}: fields changed: {sorted(s)}")
    river = s["river"].strip()
    if NOT_RIVER.search(river):
        continue
    found = {}
    for year, r in s["data"].items():
        if "breakup" not in r:
            stop(f"{s['name']} {year}: no breakup field")
        if not r["breakup"]:
            continue
        d = datetime.date.fromisoformat(r["breakup"])
        if d.year != int(year):
            skipped["wrong year"].append((s["name"], year, r["breakup"]))
        elif not 2 <= d.month <= 8:
            skipped["not spring"].append((s["name"], year, r["breakup"]))
        else:
            found[d.year] = d
    if found:
        sites[sid] = (" ".join(s["name"].split()), FULL_NAME.get(river, river), s["location"].strip())
        dates[sid] = dict(sorted(found.items()))
for why, rows in skipped.items():
    print(f"left out, {why}: {rows}")
    if len(rows) > 15:
        stop(f"{len(rows)} dates left out: {why}")
if len({n for n, _, _ in sites.values()}) != len(sites):
    stop("two sites share a name")
order = sorted(sites, key=lambda i: (sites[i][1], sites[i][0]))
last = max(max(v) for v in dates.values())

write("breakup-dates.csv", ["site_id", "site", "river", "place", "year", "breakup_date", "day_of_year"],
      [[i, *sites[i], y, d.isoformat(), common_day(d)] for i in order for y, d in dates[i].items()])

rows = []
for i in order:
    days = {y: common_day(d) for y, d in dates[i].items()}
    early, late = min(days, key=lambda y: (days[y], -y)), min(days, key=lambda y: (-days[y], -y))
    rows.append([i, *sites[i], len(days), min(days), max(days), round(mean(days.values()), 1), as_date(mean(days.values())),
                 dates[i][early].isoformat(), dates[i][late].isoformat()])
write("sites.csv", ["site_id", "site", "river", "place", "years", "first_year", "last_year", "average_day", "average_date",
                    "earliest_breakup", "latest_breakup"], rows)

n = {y: common_day(d) for y, d in dates[NENANA].items()}
if sorted(n) != list(range(1917, max(n) + 1)) or max(n) < last:
    stop("Nenana has a gap")
rows = []
for y in sorted(n):
    window = [n[k] for k in range(y - SPAN + 1, y + 1) if k in n]
    avg = mean(window) if len(window) == SPAN else None
    rows.append([y, dates[NENANA][y].isoformat(), n[y], "" if avg is None else f"{avg:.1f}", "" if avg is None else as_date(avg)])
write("nenana.csv", ["year", "breakup_date", "day_of_year", "average_day_30_years", "average_date_30_years"], rows)

rows = []
for i in order:
    a = [common_day(d) for y, d in dates[i].items() if EARLY[0] <= y <= EARLY[1]]
    b = [common_day(d) for y, d in dates[i].items() if last - SPAN < y <= last]
    if len(a) >= ENOUGH and len(b) >= ENOUGH:
        rows.append([i, *sites[i], len(a), round(mean(a), 1), as_date(mean(a)), f"{last - SPAN + 1}-{last}", len(b), round(mean(b), 1),
                     as_date(mean(b)), round(mean(a) - mean(b), 1)])
if len(rows) < 9:
    stop(f"only {len(rows)} sites have long records")
write("change-by-site.csv", ["site_id", "site", "river", "place", "years_1917_1946", "average_day_1917_1946", "average_date_1917_1946",
                             "recent_period", "years_recent", "average_day_recent", "average_date_recent", "days_earlier"],
      sorted(rows, key=lambda r: -r[-1]))
print(f"{sum(map(len, dates.values()))} dates at {len(sites)} river sites, {min(min(v) for v in dates.values())} to {last}")
