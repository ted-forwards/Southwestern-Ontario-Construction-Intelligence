import csv, io, json, re, pathlib, urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from urllib.parse import urlsplit

def future_notice(value):
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            # Unknown closing timezone: exclude on the closing day.
            dt = dt.replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=ZoneInfo("America/Toronto"))
        return dt > datetime.now(timezone.utc)
    except (ValueError, TypeError):
        return False


URL = "https://canadabuys.canada.ca/opendata/pub/openTenderNotice-ouvertAvisAppelOffres.csv"
with urllib.request.urlopen(URL, timeout=90) as response:
    raw = response.read()
reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
fields = {"title":"title-titre-eng","id":"referenceNumber-numeroReference","buyer":"contractingEntityName-nomEntitContractante-eng","region":"regionsOfDelivery-regionsLivraison-eng","closes":"tenderClosingDate-appelOffresDateCloture","url":"noticeURL-URLavis-eng"}
category = "procurementCategory-categorieApprovisionnement"
missing = set(fields.values()) | {category}
missing -= set(reader.fieldnames or [])
if missing:
    raise ValueError(f"Source schema changed: {missing}")
records = {}
total = 0
duplicates = 0
invalid_urls = 0
for row in reader:
    total += 1
    r = {k:(row.get(v) or "").strip() for k,v in fields.items()}
    if not re.search(r'\bOntario\b', r["region"], re.I) or not r["id"] or not r["title"]:
        continue
    r["construction"] = "CNST" in (row.get(category) or "") or bool(re.search(r'\b(construction|roofing|paving|excavation|renovation|watermain|rehabilitation|engineering|demolition|electrical|mechanical)\b',r["title"],re.I))
    if future_notice(r["closes"]):
        if r["url"]:
            try:
                u = urlsplit(r["url"])
                if u.scheme not in {"http","https"} or not u.hostname or u.username or u.password:
                    raise ValueError("Invalid URL")
            except ValueError:
                r["url"] = ""
                invalid_urls += 1
        r["source"] = "CanadaBuys"
        r["status"] = "open notice"
        r["category"] = (row.get(category) or "").strip()
        if r["id"] in records:
            duplicates += 1
            if records[r["id"]] != r:
                raise ValueError("Conflicting duplicate tender ID: " + r["id"])
        records[r["id"]] = r
if not total:
    raise ValueError("Empty source; preserving previous snapshot")
path = pathlib.Path("data/live-tenders.json")
path.parent.mkdir(exist_ok=True)
tmp = path.with_suffix(".tmp")
tmp.write_text(json.dumps({"updated":datetime.now(timezone.utc).isoformat(timespec="seconds"),"source":"CanadaBuys","health":{"sourceRows":total,"published":len(records),"duplicates":duplicates,"invalidUrls":invalid_urls},"records":sorted(records.values(),key=lambda r:r["closes"] or "9999")},ensure_ascii=False,indent=2),encoding="utf-8")
tmp.replace(path)
print(f"Read {total}; published {len(records)} Ontario notices")
