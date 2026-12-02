"""STQA Lab 06 - Task 04: Challenge Exercise and UAT Sign-off roleplay.
Based on Lab Manual 06, Sections 6 and 7. Writes task-04-result.txt.
"""
from datetime import datetime
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[2]
RESULT = LAB_DIR / "Output" / "results" / "task-04-result.txt"
RESULT.parent.mkdir(parents=True, exist_ok=True)

lines = [
    "LAB 06 - TASK 04: CHALLENGE EXERCISE + UAT SIGN-OFF",
    f"Generated: {datetime.now():%Y-%m-%d %H:%M}", "=" * 86,
    "PART A - SCOPING A REAL REGRESSION CYCLE",
    "Scenario: ParaBank Request Loan / REQ-LOAN-01 down-payment percentage rule has changed.", "",
    "Q1. Which Lab 03/04 Request Loan test cases MUST be re-run, and why?",
    "- Re-run the valid loan approval test and the valid loan rejection/denial test to verify both outcomes under the changed rule.",
    "- Re-run the boundary test around the loan amount/down-payment threshold (the manual's worked example refers to TC-L04-05 at $1,000).",
    "- Re-run cases just below, exactly at, and just above the required down-payment percentage; boundary values are especially sensitive to rule changes.",
    "- Re-run invalid-input cases for empty, zero, negative and non-numeric values to ensure validation still prevents an incorrect loan.",
    "- Confirm the exact IDs against the original Lab 03/04 Request Loan test-case register before submission.", "",
    "Q2. Name another module to re-test because it shares logic or data.",
    "- Accounts Overview: confirm the account and displayed balances remain correct after loan approval and down-payment deduction.",
    "- Transfer Funds and Open New Account should also be considered because they use account-balance data/logic described in the lab's BUG-EX-01 example.", "",
    "Q3. Full, Partial or Unit regression?",
    "- PARTIAL (SELECTIVE) REGRESSION. Re-run Request Loan tests affected by the changed rule and dependent account/balance tests.",
    "- It is not Unit/Confirmation regression because this is a rule change, not merely re-running one previously failed test after a bug fix.",
    "- It is not Full regression because the stated change is localized to loan approval and its dependents, rather than all shared/core infrastructure.",
    "", "=" * 86, "PART B - UAT SIGN-OFF ROLEPLAY (Bank Branch Manager)",
    "Feature              : ParaBank - Request Loan",
    "Tested By (Role)     : Bank Branch Manager (business stakeholder; QA supports UAT)",
    "Accepted?            : No - pending verified regression results and review of outstanding defects",
    "Comments / Conditions:",
    "1. Loan approval and denial must match the revised down-payment percentage rule.",
    "2. An approved loan must create the correct loan account and deduct the exact down payment from the selected funding account.",
    "3. Empty, zero, negative and non-numeric inputs must be handled safely and must not create an invalid loan.",
    "4. Accounts Overview must show correct balances after the loan transaction.",
    "5. Business acceptance should be recorded only after the regression evidence and any high-severity defect deferrals are reviewed.",
    "Signature / Date     : Parkash Menghwal (roleplay) / 2026-12-02",
    "Note                 : This is an academic UAT roleplay, not an actual business stakeholder approval.",
]
text = "\n".join(lines) + "\n"
print(text, end="")
RESULT.write_text(text, encoding="utf-8")
