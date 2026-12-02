"""
Lab 05 - Task 03 (exercise5.py)
Builds the Session Report (Section 5.3) for the Update Contact Info session.

Reads:  Output/results/charter.json            (from exercise3.py)
        Output/results/exercise4_result.txt    (from exercise4.py)
Writes: Output/results/exercise5_result.txt

Run order:  exercise3.py -> exercise4.py -> exercise5.py
Bugs are only CANDIDATES (lines flagged by exercise4). Confirm each one by hand,
then edit TESTER_ROLL / SEVERITY_OVERRIDES below if you disagree with a suggestion.
"""
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "Output" / "results"

TESTER_NAME = "Parkash Menghwal"
TESTER_ROLL = "<WRITE YOUR ROLL NO HERE>"
SEVERITY_OVERRIDES = {}  # e.g. {"BUG-UC-02": ("High", "High")}

charter = json.loads((RESULTS / "charter.json").read_text(encoding="utf-8"))
notes_file = RESULTS / "exercise4_result.txt"
session_run = notes_file.exists() and "[" in notes_file.read_text(encoding="utf-8")

lines = []
if session_run:
    txt = notes_file.read_text(encoding="utf-8")
    lines = [l for l in txt.splitlines() if re.match(r"^\[\d\d:\d\d\]", l)]
    start = re.search(r"Session started : (.+)", txt)
    end = re.search(r"Session ended   : (.+)", txt)
    start_s = start.group(1) if start else "?"
    end_s = end.group(1) if end else "?"
else:
    start_s = end_s = "(session not run yet)"

areas = {}
bugs = []
for l in lines:
    m = re.match(r"^\[(\d\d:\d\d)\] (T\d+|CRUD-Read|Interrupt)[^\[|]*\[?([^\]|]*)\]?[^|]*\| (.*)$", l)
    tag = re.search(r"\[([A-Za-z-]+)\]", l)
    if tag:
        areas[tag.group(1)] = areas.get(tag.group(1), 0) + 1
    if "CRUD-Read" in l:
        areas["CRUD-Read"] = areas.get("CRUD-Read", 0) + 1
    if "Interrupt:" in l:
        areas["Interrupt"] = areas.get("Interrupt", 0) + 1
    if "POSSIBLE BUG" in l:
        body = l.split("] ", 1)[1].replace("  ** POSSIBLE BUG **", "")
        bugs.append((l[1:6], body))

def suggest(desc):
    d = desc.lower()
    if "server error" in d:
        return "High", "Medium"
    if "<b>" in d:
        return "High", "High"
    return "Medium", "Medium"

out = []
out.append("LAB 05 - TASK 03 : SESSION REPORT")
out.append(f"Generated: {datetime.now():%Y-%m-%d %H:%M}")
out.append("=" * 70)
out.append(f"Charter               : {charter['line1']}")
out.append(f"                        {charter['line2']}")
out.append(f"Tester Name / Roll No.: {TESTER_NAME} / {TESTER_ROLL}")
out.append(f"Start Time / End Time : {start_s} / {end_s}")
out.append("")
out.append("AREAS COVERED")
if session_run:
    for k, v in sorted(areas.items()):
        out.append(f"  - {k}: {v} test(s)")
    out.append(f"  Heuristics used: {', '.join(charter['heuristics'])}")
else:
    out.append("  (Run exercise4.py first - no session notes found.)")
out.append("")
out.append("BUGS FOUND  (candidates - confirm each manually before submitting)")
if not session_run:
    out.append("  (none recorded yet)")
elif not bugs:
    out.append("  No flagged candidates in this session.")
for i, (t, body) in enumerate(bugs, 1):
    bid = f"BUG-UC-{i:02d}"
    sev, pri = SEVERITY_OVERRIDES.get(bid, suggest(body))
    out.append(f"  {bid} | found at {t} | {body}")
    out.append(f"         Severity: {sev} | Priority: {pri}")
out.append("")
out.append("QUESTIONS RAISED FOR THE TEAM")
for q in [
    "What are the intended validation rules (max length, allowed characters) for each profile field?",
    "Is a phone number required, and what format is valid?",
    "Should the zip code be checked against the state / city?",
    "Should special characters and HTML be stripped or encoded on save?",
]:
    out.append(f"  - {q}")
out.append("")
out.append("COVERAGE GAPS / WHAT WAS NOT TESTED")
for g in [
    "Other browsers and mobile view (Chrome only).",
    "Session timeout while the form is open.",
    "Two browser tabs editing the same profile at once.",
    "Server-side validation bypass (direct request) - out of scope for this lab.",
    "Accessibility (keyboard-only use, screen reader labels).",
]:
    out.append(f"  - {g}")
text = "\n".join(out)
print(text)
(RESULTS / "exercise5_result.txt").write_text(text + "\n", encoding="utf-8")
