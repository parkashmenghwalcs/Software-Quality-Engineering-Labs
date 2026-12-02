"""
Lab 05 - Task 04 (exercise6.py)
Challenge Exercise: PAIR exploratory testing of 'Find Transactions' (Accounts Overview).

Generates the shared Session Report for the pair. Fill the CONFIG block after you
finish the 20-minute pair session, then run:  python exercise6.py
Each issue records WHICH partner found it, as the lab requires.
"""
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "Output" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

# ----------------------------- CONFIG: EDIT ME -----------------------------
PARTNER_A = "Parkash Menghwal"
PARTNER_B = "<Classmate name>"
START_TIME = "<hh:mm>"
END_TIME = "<hh:mm>"
# One dict per issue you actually found. found_by must be "A" or "B".
ISSUES = [
    # {"id": "BUG-PT-01", "desc": "what happened", "severity": "Medium", "priority": "Medium", "found_by": "A"},
]
# ---------------------------------------------------------------------------

CHARTER = ("Explore the Find Transactions page with invalid, boundary and unusual search criteria "
           "(transaction ID, date, date range, amount) to discover validation gaps and incorrect results.")
IDEAS = [
    ("Find by Transaction ID", ["valid ID", "letters instead of digits", "negative number", "very long number", "empty"]),
    ("Find by Date", ["valid MM-DD-YYYY", "wrong format (2026/12/01)", "impossible date (02-30-2026)", "future date", "empty"]),
    ("Find by Date Range", ["from > to", "same day", "range with no transactions", "one side blank"]),
    ("Find by Amount", ["valid amount", "0", "negative amount", "letters", "many decimals (10.999)", "huge value"]),
    ("Interrupt", ["search then browser back", "refresh results page", "switch account in dropdown mid-search"]),
]

out = []
out.append("LAB 05 - TASK 04 : PAIR EXPLORATORY TESTING - SHARED SESSION REPORT")
out.append(f"Generated: {datetime.now():%Y-%m-%d %H:%M}")
out.append("=" * 70)
out.append("Target       : ParaBank - Find Transactions (under Accounts Overview)")
out.append("Time-box     : 20 minutes; swap Driver/Navigator at the 10-minute mark")
out.append(f"Charter      : {CHARTER}")
out.append(f"Start / End  : {START_TIME} / {END_TIME}")
out.append("")
out.append("ROLES")
out.append(f"  00:00-10:00  Driver = {PARTNER_A} | Navigator = {PARTNER_B}")
out.append(f"  10:00-20:00  Driver = {PARTNER_B} | Navigator = {PARTNER_A}")
out.append("")
out.append("TEST IDEAS PLANNED (tick off during the session)")
for group, items in IDEAS:
    out.append(f"  {group}:")
    for it in items:
        out.append(f"    [ ] {it}")
out.append("")
out.append("ISSUES FOUND (with finder)")
if not ISSUES:
    out.append("  (none entered yet - add them to ISSUES in this file and re-run)")
for i in ISSUES:
    who = PARTNER_A if i["found_by"] == "A" else PARTNER_B
    out.append(f"  {i['id']} | {i['desc']} | Severity: {i['severity']} | Priority: {i['priority']} | Found by: {who}")
out.append("")
out.append("COVERAGE GAPS")
out.append("  - Fill in after the session: what you did NOT get to in 20 minutes.")
text = "\n".join(out)
print(text)
(RESULTS / "exercise6_result.txt").write_text(text + "\n", encoding="utf-8")
