"""Download the river ice break-up database of the National Weather Service's Alaska-Pacific River Forecast Center.
    python3 scripts/fetch.py        (standard library only)

Writes archive/breakupData.json as downloaded and archive/sources.json (URL, bytes, sha256, dates).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.weather.gov/source/aprfc/breakupData.json"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120) as r:
            body, modified = r.read(), r.headers.get("Last-Modified", "")
        sites = json.loads(body)
        break
    except Exception as e:  # noqa: BLE001 - retry network errors and cut-off replies, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
if not isinstance(sites, dict) or len(sites) < 400:
    raise SystemExit(f"fetch: expected at least 400 sites, got {len(sites)}")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "breakupData.json").write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "breakupData.json", "url": URL, "bytes": len(body),
                   "sha256": hashlib.sha256(body).hexdigest(), "lastModified": modified}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(sites)} sites, {len(body)} bytes, source last changed {modified}")
