"""Build licensed vehicles in Great Britain and the UK by body type and fuel type, at the end of each quarter
(year-ends from 1994), from the Department for Transport's vehicle licensing statistics, table VEH1103b.

The table's address changes with each release, so the build finds it on the GOV.UK content API page for the
vehicle licensing data tables (attachment title "Licensed vehicles at the end of the quarter by body type and fuel
type"), reads the ODS with the standard library and converts thousands to whole vehicles.
Writes data/licensed-vehicles.csv. Run: python3 scripts/build.py
"""
import csv
import io
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "https://www.gov.uk/api/content/government/statistical-data-sets/vehicle-licensing-statistics-data-tables"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
NS = {"table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0", "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
      "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0"}
T, O = "{%s}" % NS["table"], "{%s}" % NS["office"]
FUELS = ["Petrol", "Diesel", "Hybrid electric - petrol", "Hybrid electric - diesel", "Plug-in hybrid electric - petrol",
         "Plug-in hybrid electric - diesel", "Battery electric", "Range extended electric", "Fuel cell electric", "Gas",
         "Other fuel types", "Total"]
COLS = ["petrol", "diesel", "hybrid_petrol", "hybrid_diesel", "plug_in_hybrid_petrol", "plug_in_hybrid_diesel",
        "battery_electric", "range_extended_electric", "fuel_cell_electric", "gas", "other", "total"]
QEND = {"Q1": "03-31", "Q2": "06-30", "Q3": "09-30", "Q4": "12-31"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read()


def ods_sheet(raw, name):
    root = ET.fromstring(zipfile.ZipFile(io.BytesIO(raw)).read("content.xml"))
    table = next(t for t in root.iter(T + "table") if t.get(T + "name") == name)
    rows = []
    for r in table.iter(T + "table-row"):
        cells = []
        for c in r:
            if c.tag not in (T + "table-cell", T + "covered-table-cell"):
                continue
            v = c.get(O + "value")
            if v is None:
                v = "\n".join("".join(p.itertext()) for p in c.findall("text:p", NS))
            cells.extend([v] * min(int(c.get(T + "number-columns-repeated", "1")), 50))
        rows.extend([cells] * min(int(r.get(T + "number-rows-repeated", "1")), 2))
    return rows


def main():
    page = json.loads(get(PAGE))
    url = next(a["url"] for a in page["details"]["attachments"]
               if a.get("title", "").startswith("Licensed vehicles at the end of the quarter by body type and fuel type") and a["url"].endswith(".ods"))
    rows = ods_sheet(get(url), "VEH1103b_All")
    hi = next(i for i, r in enumerate(rows) if r and r[0] == "Geography")
    head = rows[hi]
    assert head[:4] == ["Geography", "Date", "Units", "Body Type"] and head[4:16] == FUELS, head
    out, seen = [], set()
    for r in rows[hi + 1:]:
        if len(r) < 16 or not r[0]:
            continue
        m = re.match(r"(\d{4}) (Q[1-4])", r[1])
        assert m and r[2] == "Thousands", r[:4]
        key = (r[0], m.group(1), m.group(2), r[3])
        if key in seen:
            continue
        seen.add(key)
        vals = [str(round(float(v) * 1000)) if v not in ("", "[low]", "[x]") else "" for v in r[4:16]]
        out.append([f"{m.group(1)}-{m.group(2)}", f"{m.group(1)}-{QEND[m.group(2)]}", r[0], r[3], *vals])
    out.sort(key=lambda x: (x[0], x[2], x[3]))
    assert len(out) > 3000, len(out)
    with open(ROOT / "data" / "licensed-vehicles.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["quarter", "quarter_end", "geography", "body_type", *COLS])
        w.writerows(out)
    print(f"{len(out)} rows, {out[0][0]} to {out[-1][0]}, from {url}")


if __name__ == "__main__":
    main()
