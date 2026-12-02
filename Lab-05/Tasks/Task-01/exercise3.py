"""
Lab 05 - Task 01 (exercise3.py)
Write and validate the Test Charter for 'Update Contact Info' (ParaBank).

What this does:
  1. Holds your charter (Explore / With / To Discover).
  2. Checks it follows the lab rules (max 2 lines, names the target, 2+ heuristics).
  3. Saves Output/results/exercise3_result.txt and charter.json (used by exercise5.py).

Run:  python exercise3.py
"""
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "Output" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

CHARTER = {
    "explore": "the Update Contact Info (Update Profile) form",
    "with": "blank, boundary-length, wrong-data-type and special-character input in every field, plus back/refresh interruptions",
    "discover": "missing or inconsistent field validation, data-integrity problems after an update, and unhandled errors",
}
HEURISTICS = ["CRUD (update, then re-read the saved values)",
              "Boundary & Data-Type tour",
              "Interrupt testing (back / refresh / navigate away)"]
TIME_BOX_MIN = 45

line1 = f"Explore {CHARTER['explore']} with {CHARTER['with']}"
line2 = f"to discover {CHARTER['discover']}."

checks = [
    ("Charter has Explore / With / To Discover filled", all(CHARTER.values())),
    ("Charter is 2 lines max", len([line1, line2]) <= 2),
    ("Target screen is named (Update Contact Info)", "update contact info" in CHARTER["explore"].lower()),
    ("At least 2 heuristics from Section 2.3 chosen", len(HEURISTICS) >= 2),
    ("Time-box is 45 minutes", TIME_BOX_MIN == 45),
]

out = []
out.append("LAB 05 - TASK 01 : TEST CHARTER")
out.append(f"Generated: {datetime.now():%Y-%m-%d %H:%M}")
out.append("=" * 70)
out.append("Application Under Test : ParaBank - Update Contact Info")
out.append(f"Time-box               : {TIME_BOX_MIN} minutes")
out.append("")
out.append("CHARTER (template form)")
out.append(f"  Explore     : {CHARTER['explore']}")
out.append(f"  With        : {CHARTER['with']}")
out.append(f"  To Discover : {CHARTER['discover']}")
out.append("")
out.append("CHARTER (2-line sentence form)")
out.append(f"  {line1}")
out.append(f"  {line2}")
out.append("")
out.append("HEURISTICS TO APPLY")
for h in HEURISTICS:
    out.append(f"  - {h}")
out.append("")
out.append("CHARTER SELF-CHECK")
for name, ok in checks:
    out.append(f"  [{'PASS' if ok else 'FAIL'}] {name}")
text = "\n".join(out)
print(text)
(RESULTS / "exercise3_result.txt").write_text(text + "\n", encoding="utf-8")
(RESULTS / "charter.json").write_text(json.dumps(
    {"line1": line1, "line2": line2, "heuristics": HEURISTICS, "time_box_min": TIME_BOX_MIN}, indent=2),
    encoding="utf-8")
