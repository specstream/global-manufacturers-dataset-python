"""The checks run before every upload: 5,000 unique rows, no email address, no phone number
and no URL with a query string in any file."""
import csv
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "data/global_manufacturers_directory_2026.csv"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w.])(?:\+|00)?\d[\d\s().-]{7,}\d(?![\w.])")
# Numbers, dates and UUIDs match a phone pattern by shape; they are checked against their own.
SHAPES = {
    "Web authority rank": r"^\d*$",
    "Confidence": r"^(0|1)(\.\d+)?$",
    "Overture ID": r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    "Overture release date": r"^\d{4}-\d\d-\d\d$",
}

rows = list(csv.DictReader(open(PATH, encoding="utf-8")))
emails = sum(1 for r in rows for v in r.values() if EMAIL.search(v))
phones = sum(1 for r in rows for c, v in r.items() if c not in SHAPES and PHONE.search(v))
shapes = sum(1 for r in rows for c, p in SHAPES.items() if not re.match(p, r[c]))
queries = sum(1 for r in rows for c in ("Website", "Source") if "?" in r[c] or "#" in r[c])
unique = len({r["Overture ID"] for r in rows})
print(f"rows {len(rows)}, unique {unique}, emails {emails}, phones {phones}, url queries {queries}, bad shapes {shapes}")
assert len(rows) == unique == 5000 and emails == phones == queries == shapes == 0
print("PASS")
