"""STQA Lab 06 - Task 02: Test Summary Report.
Uses only evidence visible in the submitted repository archive; does not invent
missing pass/fail/defect counts. Writes Lab-06/Output/results/task-02-result.txt.
"""
from datetime import datetime
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[2]
RESULT = LAB_DIR / "Output" / "results" / "task-02-result.txt"
RESULT.parent.mkdir(parents=True, exist_ok=True)

lines = [
    "LAB 06 - TASK 02: TEST SUMMARY REPORT",
    f"Generated: {datetime.now():%Y-%m-%d %H:%M}", "=" * 78,
    "Project / Application        : SauceDemo + ParaBank (cumulative Labs 01-05)",
    "Test Period                  : Not fully documented in the available lab result files",
    "Features Tested              :",
    "    - Lab 01: browser navigation, back/forward, refresh/title checks (4 results marked PASS)",
    "    - Lab 02: locating elements by ID, Name, CSS Selector and XPath (4 results marked PASSED)",
    "    - Lab 03: registration, checkbox, radio-button and dropdown exercises (execution status says TO BE CONFIRMED)",
    "    - Lab 05: ParaBank Update Contact Info exploratory charter; Task 02 session evidence exists, but result placeholder says not run",
    "    - Lab 05: session report and pair-testing report contain incomplete/session-pending fields",
    "Features NOT Tested (and why) :",
    "    - Lab 04 evidence is not present in the supplied repository archive; coverage cannot be confirmed",
    "    - Lab 03 execution outcomes are not confirmed in the saved result files",
    "    - Lab 05 session/report fields still require tester confirmation",
    "Total Test Cases Executed    : 8 confirmed PASS records (Lab 01 + Lab 02); additional execution count unavailable",
    "Passed / Failed / Blocked    : 8 confirmed PASS / Not reliably recorded / Not reliably recorded",
    "Defects Found / Fixed / Open : Not reliably countable from the supplied result files and defect register",
    "Overall Quality Assessment   : Incomplete evidence - a reliable overall product quality rating cannot yet be assigned",
    "Recommendation               : HOLD pending completion/verification of Labs 03-05 evidence and defect status",
    "Evidence note                : Lab 01 and Lab 02 result files explicitly report PASS/PASSED; Lab 03 files say TO BE CONFIRMED; Lab 05 includes a PLACEHOLDER / session-pending report.",
    "Action required              : Update this report with actual cumulative Pass/Fail/Blocked and Found/Fixed/Open counts after checking original lab execution records.",
]
text = "\n".join(lines) + "\n"
print(text, end="")
RESULT.write_text(text, encoding="utf-8")
