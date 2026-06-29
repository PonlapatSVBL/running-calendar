#!/usr/bin/env python3
"""Parse full_marathon_calendar_2026.md -> plan.json (the app's editable data source).
Re-run after editing the .md:  python build_plan.py
"""
import json, re, sys
from pathlib import Path

SRC = Path(__file__).parent / "full_marathon_calendar_2026.md"
OUT = Path(__file__).parent / "plan.json"

# Type styling/labels. "Easy Run + Strides" folds into the Easy bucket.
TYPES = {
    "Recovery Run":      {"th": "ฟื้นฟู",        "key": "recovery", "color": "#8FBF9F"},
    "Easy Run":          {"th": "อีซี่",          "key": "easy",     "color": "#6BA4C9"},
    "Easy Run + Strides":{"th": "อีซี่ + สไตรด์",  "key": "easy",     "color": "#6BA4C9"},
    "Quality Workout":   {"th": "คุณภาพ",        "key": "quality",  "color": "#E0894A"},
    "Long Run":          {"th": "ลองรัน",         "key": "long",     "color": "#B5739E"},
    "Strength Training": {"th": "เวทเทรน",        "key": "strength", "color": "#9A9A9A"},
    "Marathon Race":     {"th": "แข่งมาราธอน",    "key": "race",     "color": "#D9534F"},
}
PHASES = {
    "Foundation": {"th": "ปูพื้นฐาน",          "tint": "#EAF2EC"},
    "Build":      {"th": "สร้างความแข็งแกร่ง", "tint": "#E8F0F6"},
    "Peak":       {"th": "พีค",                "tint": "#F8ECE0"},
    "Taper":      {"th": "เทเปอร์",            "tint": "#F2EAF0"},
    "Race":       {"th": "วันแข่ง",            "tint": "#FBEAE9"},
}

def clean(v):
    return v.replace("\\<", "<").replace("\\|", "|").strip()

def km_of(dist):
    # numeric km for bar scaling/presence: upper bound of a range, else the number; "-" -> 0
    nums = re.findall(r"\d+(?:\.\d+)?", dist)
    return float(nums[-1]) if nums else 0.0

def main():
    text = SRC.read_text(encoding="utf-8")
    plan = []
    # split into day blocks on headings: ### 2026-06-30 | Week 1 | Foundation
    blocks = re.split(r"\n### ", text)
    for blk in blocks:
        m = re.match(r"(\d{4}-\d{2}-\d{2})\s*\\?\|\s*Week\s*(\d+)\s*\\?\|\s*(\w+)", blk)
        if not m:
            continue
        date, week, phase = m.group(1), int(m.group(2)), m.group(3)
        fields = dict(re.findall(r"^-\s+([A-Za-z ]+?):\s*(.+)$", blk, re.M))
        fields = {k.strip(): clean(v) for k, v in fields.items()}
        typ = fields.get("Type", "")
        dist = fields.get("Distance", "-")
        plan.append({
            "date": date, "week": week, "phase": phase, "type": typ,
            "dist": "" if dist in ("-", "") else dist,
            "km": km_of(dist),
            "pace": fields.get("Pace") or fields.get("Goal pace") or "",
            "hr": fields.get("Heart Rate", ""),
            "note": fields.get("Purpose") or fields.get("Strategy") or "",
        })

    # META from the Goal section
    goal = re.search(r"Goal:\s*(.+)", text)
    pace = re.search(r"Target pace:\s*(.+)", text)
    race = re.search(r"Race:\s*(.+)", text)
    meta = {
        "goal": clean(goal.group(1)) if goal else "",
        "targetPace": clean(pace.group(1)) if pace else "",
        "raceDate": plan[-1]["date"] if plan else "",
        "raceLabel": clean(race.group(1)) if race else "",
    }

    unknown = sorted({p["type"] for p in plan} - set(TYPES))
    if unknown:
        print(f"WARNING: types with no styling, add them to TYPES: {unknown}", file=sys.stderr)

    OUT.write_text(json.dumps(
        {"meta": meta, "types": TYPES, "phases": PHASES, "plan": plan},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {OUT} — {len(plan)} days")

if __name__ == "__main__":
    main()
    # ponytail: sanity self-check — fails loudly if the parser silently drops data
    data = json.loads(OUT.read_text(encoding="utf-8"))
    assert len(data["plan"]) == 153, f"expected 153 days, got {len(data['plan'])}"
    assert data["plan"][-1]["type"] == "Marathon Race", "last day should be the race"
    assert data["plan"][0]["date"] == "2026-06-30", "first day mismatch"
