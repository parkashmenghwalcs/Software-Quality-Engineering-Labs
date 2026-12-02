"""STQA Lab 06 - Task 03: Test Closure Checklist.
Evaluates the five criteria in Lab Manual 06, Section 5. Unknown evidence is
not silently treated as Yes. Writes task-03-result.txt.
"""
from datetime import datetime
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[2]
RESULT = LAB_DIR / "Output" / "results" / "task-03-result.txt"
RESULT.parent.mkdir(parents=True, exist_ok=True)

items = [
    ("All planned test cases have been executed.", "No", "Lab 03 results still say TO BE CONFIRMED; Lab 05 reports include a not-run placeholder/session-pending fields, and Lab 04 evidence is absent from the supplied archive."),
    ("All High-priority/High-severity defects are closed or have an approved deferral.", "N-A", "The supplied files do not contain a complete defect register or documented approval/deferral status. Verify the actual defect log before sign-off."),
    ("No new High-severity defects were found in the last regression cycle.", "N-A", "No completed regression-cycle defect results are available in the supplied archive."),
    ("Test environment data/logs have been archived.", "No", "Some screenshots and result files are present, but complete environment data/logs are not evidenced for every lab."),
    ("Lessons learned from this cycle have been documented for the next one.", "Yes", "Lessons learned are recorded below in this closure report."),
]
lessons = [
    "Perform impact analysis before selecting regression tests; include changed modules and dependent modules that share data or logic.",
    "Re-test Transfer Funds and Accounts Overview when account-balance logic may be affected by a banking change.",
    "Keep test-case IDs consistent across labs so prior tests can be selected into a regression suite.",
    "Record execution status, severity, priority, defect owner and closure/deferral decision for every defect.",
    "Archive screenshots, result files, environment details and test data before requesting closure.",
]
lines = ["LAB 06 - TASK 03: TEST CLOSURE CHECKLIST", f"Generated: {datetime.now():%Y-%m-%d %H:%M}", "=" * 110,
         f"{'Closure Criterion':<82}{'Yes / No / N-A':<16}Justification", "-" * 110]
for criterion, status, reason in items:
    lines.append(f"{criterion:<82}{status:<16}{reason}")
unmet = [x for x in items if x[1] == "No"]
unknown = [x for x in items if x[1] == "N-A"]
lines += ["", "CLOSURE DECISION"]
if unmet or unknown:
    lines.append("NOT READY FOR FINAL TEST CLOSURE: one or more criteria are No or cannot yet be verified.")
    lines.append("Complete missing execution evidence and defect review; obtain explicit acceptance of any residual risk before closure.")
else:
    lines.append("All closure criteria met; testing may be closed for this cycle.")
lines += ["", "LESSONS LEARNED"] + [f"- {lesson}" for lesson in lessons]
text = "\n".join(lines) + "\n"
print(text, end="")
RESULT.write_text(text, encoding="utf-8")
