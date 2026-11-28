"""Track observed public database changes, not independently verified events."""
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone, timedelta
root = Path(__file__).resolve().parents[1]
data = root / "data"
out = data / "monitoring.json"
state = data / "monitoring-state.json"
fields = ("name","city","sector","phone","website","address","contact","contactEvidence","lastResearchDate","score","confidence","procurementStatus","employeeEvidence","fleetSize")
def read(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
def write(p, obj):
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    tmp.replace(p)
def present(v):
    return bool(str(v or "").strip()) and str(v).strip().lower() not in {"unknown","not verified","not available","n/a"}
def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def main():
    rows = read(data/"companies.json", [])
    if not rows or len({x["id"] for x in rows}) != len(rows):
        raise ValueError("Empty database or duplicate IDs")
    now = datetime.now(timezone.utc)
    day = now.date().isoformat()
    old = read(state, {})
    current = {x["id"]: {k:digest(x.get(k)) for k in fields} for x in rows}
    previous = old.get("companies", {})
    events = []
    if previous:
        for x in rows:
            i=x["id"]
            changed=[k for k in fields if previous.get(i,{}).get(k)!=current[i][k]]
            if changed:
                events.append({"date":day,"id":i,"name":x["name"],"type":"updated" if i in previous else "added","fields":changed})
        for i in sorted(previous.keys()-current.keys()):
            events.append({"date":day,"id":i,"name":i,"type":"removed","fields":[]})
    report=read(out,{"history":[],"events":[]})
    metrics={"date":day,"companies":len(rows),"contactRoutes":sum(present(x.get("phone")) or str(x.get("website") or "").startswith(("https://","http://")) for x in rows),"addresses":sum(present(x.get("address")) for x in rows),"researchDates":sum(present(x.get("lastResearchDate")) for x in rows),"recordedAwards":sum(str(x.get("procurementStatus") or "").lower().startswith("recorded award") for x in rows)}
    cutoff=(now.date()-timedelta(days=89)).isoformat()
    history=[x for x in report["history"] if cutoff<=x["date"]<day]+[metrics]
    recent=[x for x in report["events"]+events if x["date"]>=cutoff]
    week=(now.date()-timedelta(days=6)).isoformat()
    weekly=[x for x in recent if x["date"]>=week]
    write(out,{"updated":now.isoformat(),"baseline":old.get("baseline",day),"history":history,"events":recent,"weekly":{"from":week,"changedCompanies":len({x["id"] for x in weekly}),"events":len(weekly),"added":sum(x["type"]=="added" for x in weekly),"procurementChanges":sum("procurementStatus" in x["fields"] for x in weekly)}})
    write(state,{"baseline":old.get("baseline",day),"companies":current})
    print(f"Observed {len(events)} changes across {len(rows)} records")
if __name__=="__main__":
    main()
