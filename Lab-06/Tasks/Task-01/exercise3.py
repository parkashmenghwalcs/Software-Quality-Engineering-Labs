"""STQA Lab 06 - Task 01: Build a Regression Test Suite.
Self-contained worksheet based on Lab Manual 06, Section 3.2.
Run from the repository root or this file's directory:
    python .\Lab-06\Tasks\Task-01\exercise3.py
Writes Lab-06/Output/results/task-01-result.txt.
"""
from datetime import datetime
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[2]
RESULT = LAB_DIR / "Output" / "results" / "task-01-result.txt"
RESULT.parent.mkdir(parents=True, exist_ok=True)

# Eight cases (within the manual's required 6-8 range). IDs/features follow
# the Lab 06 worked example and the existing semester worksheet draft.
# Replace any ID that differs from the student's original test-case register.
CASES = [
    ("TC-L01-03", "SauceDemo Login - valid credentials", "High", "Core entry point; all authenticated workflows depend on successful login."),
    ("TC-L01-07", "SauceDemo Login - locked_out_user", "Medium", "Security/access-control edge case; failure can prevent legitimate or permit illegitimate access."),
    ("TC-L03-11", "ParaBank Transfer Funds - valid transfer", "High", "Business-critical money movement; shares account-balance logic with other banking features."),
    ("TC-L04-05", "ParaBank Request Loan - boundary ($1,000)", "High", "Loan approval boundary is directly relevant to the changed REQ-LOAN-01 rule."),
    ("TC-L02-02", "SauceDemo problem_user - broken product image", "Low", "Known cosmetic issue with low business impact; can be excluded from this selective cycle and revisited for UI release."),
    ("TC-L05-01", "ParaBank Open New Account - negative deposit / BUG-EX-01", "High", "Previously described negative-deposit defect and shared account-balance logic make this a high-risk regression target."),
    ("TC-L03-04", "ParaBank Accounts Overview - balance display", "High", "Verify balances after loan funding and other account operations; dependent on shared balance data."),
    ("TC-L01-05", "SauceDemo Checkout - complete order", "Medium", "Core purchase workflow with business impact; include in a broader/full regression, but not directly affected by the loan-rule change."),
]

lines = [
    "LAB 06 - TASK 01: REGRESSION TEST SUITE WORKSHEET",
    f"Generated: {datetime.now():%Y-%m-%d %H:%M}", "=" * 112,
    "Change scenario: ParaBank Request Loan (REQ-LOAN-01) down-payment percentage rule changed.",
    "Selection approach: Partial (selective) regression - changed loan rule plus dependent account/balance modules.",
    "Note: Confirm each TC ID against your original Lab 01-05 test-case register before final submission.", "",
    f"{'TC ID':<14}{'Feature / Module':<62}{'Priority':<12}Why Included / Excluded",
    "-" * 112,
]
for tc, feature, priority, why in CASES:
    lines.append(f"{tc:<14}{feature[:60]:<62}{priority:<12}{why}")
lines += ["", f"Total selected/reviewed: {len(CASES)} test cases (manual requirement: 6-8).",
          "Regression decision: Re-run Request Loan boundary/approval/validation cases and dependent balance/account tests.",
          "The cosmetic problem_user image case is excluded from this selective cycle; retain it for a UI-focused full regression."]
text = "\n".join(lines) + "\n"
print(text, end="")
RESULT.write_text(text, encoding="utf-8")
