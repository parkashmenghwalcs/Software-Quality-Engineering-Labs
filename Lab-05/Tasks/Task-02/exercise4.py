"""
Lab 05 - Task 02 (exercise4.py)
Time-boxed (45 min) exploratory session on ParaBank 'Update Contact Info'.

The script drives the browser through Boundary / Data-Type / CRUD / Interrupt ideas
and writes a timestamped note for EVERY action (like the lab's Session Notes table).
It also saves a screenshot per test into Output/screenshots/Task-02/.

IMPORTANT: it records what the site DID. Whether something is really a bug is
your judgement - check every 'POSSIBLE BUG' line yourself before reporting it.

Setup (once):   pip install selenium        (Chrome must be installed)
Run:            python exercise4.py
Login:          demo account from Lab 03, or one you registered at
                https://parabank.parasoft.com/parabank/register.htm
"""
import re
import time
from datetime import datetime
from getpass import getpass
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import NoAlertPresentException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://parabank.parasoft.com/parabank"
TIME_BOX_SECONDS = 45 * 60
ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "Output" / "results"
SHOTS = ROOT / "Output" / "screenshots" / "Task-02"
RESULTS.mkdir(parents=True, exist_ok=True)
SHOTS.mkdir(parents=True, exist_ok=True)

FIELDS = {
    "first": "customer.firstName", "last": "customer.lastName",
    "street": "customer.address.street", "city": "customer.address.city",
    "state": "customer.address.state", "zip": "customer.address.zipCode",
    "phone": "customer.phoneNumber",
}

notes = []
START = time.time()


def stamp():
    s = int(time.time() - START)
    return f"{s // 60:02d}:{s % 60:02d}"


def log(action, observation, flag=False):
    line = f"[{stamp()}] {action} | {observation}" + ("  ** POSSIBLE BUG **" if flag else "")
    notes.append(line)
    print(line)


def login(driver, user, pwd):
    driver.get(BASE_URL + "/index.htm")
    driver.find_element(By.NAME, "username").send_keys(user)
    driver.find_element(By.NAME, "password").send_keys(pwd)
    driver.find_element(By.CSS_SELECTOR, "input[value='Log In']").click()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.LINK_TEXT, "Log Out")))


def open_form(driver):
    driver.get(BASE_URL + "/updateprofile.htm")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, FIELDS["first"])))


def read_form(driver):
    return {k: driver.find_element(By.ID, v).get_attribute("value") for k, v in FIELDS.items()}


def fill_form(driver, values):
    for k, v in values.items():  # JS set so emoji / long text work reliably
        el = driver.find_element(By.ID, FIELDS[k])
        driver.execute_script("arguments[0].value = arguments[1];", el, v)


def submit_and_read(driver):
    driver.find_element(By.CSS_SELECTOR, "input[value='Update Profile']").click()
    time.sleep(1.5)
    src = driver.page_source
    if "internal error" in src.lower():
        return "SERVER ERROR", "Page shows an internal error message"
    errs = [e.text.strip() for e in driver.find_elements(By.CSS_SELECTOR, ".error") if e.text.strip()]
    if errs:
        return "REJECTED", " / ".join(errs)
    res = driver.find_elements(By.ID, "updateProfileResult")
    if res and res[0].is_displayed() and "updated" in res[0].text.lower():
        return "ACCEPTED", "Profile Updated message shown"
    return "NO CLEAR RESPONSE", driver.title


def shot(driver, name):
    safe = re.sub(r"[^A-Za-z0-9_-]+", "_", name)[:60]
    driver.save_screenshot(str(SHOTS / f"{safe}.png"))


def build_cases():
    c = []
    n = 0

    def add(heur, desc, over, expect):
        nonlocal n
        n += 1
        c.append((f"T{n:02d}", heur, desc, over, expect))

    add("CRUD-Update", "Valid update: change phone to 03001234567", {"phone": "03001234567"}, "accept")
    for k in FIELDS:
        add("Boundary-Blank", f"Leave '{k}' blank", {k: ""}, "reject")
    add("Boundary-Length", "256-char first name", {"first": "A" * 256}, "review")
    add("Boundary-Length", "1000-char street address", {"street": "B" * 1000}, "review")
    add("Boundary-Length", "300-digit phone", {"phone": "9" * 300}, "reject")
    add("Boundary-Space", "Spaces only in first name", {"first": "     "}, "reject")
    add("DataType", "Digits in first name (12345)", {"first": "12345"}, "reject")
    add("DataType", "Letters in zip code (ABCDE)", {"zip": "ABCDE"}, "reject")
    add("DataType", "Letters in phone (abc-def-ghij)", {"phone": "abc-def-ghij"}, "reject")
    add("DataType", "Negative zip code (-15212)", {"zip": "-15212"}, "reject")
    add("DataType", "Zip with 20 digits", {"zip": "1" * 20}, "reject")
    add("Special-Char", "Apostrophe in last name (O'Brien)", {"last": "O'Brien"}, "accept")
    add("Special-Char", "Double quote in city", {"city": 'Pitts"burgh'}, "review")
    add("Special-Char", "HTML tag in first name (<b>x</b>)", {"first": "<b>x</b>"}, "reject")
    add("Special-Char", "Percent sign in street (100%)", {"street": "100% Main St"}, "review")
    add("Special-Char", "Emoji in city", {"city": "Karachi \U0001F600"}, "review")
    add("Special-Char", "State lowercase + number (p4)", {"state": "p4"}, "reject")
    return c


def main():
    user = input("ParaBank username [john]: ").strip() or "john"
    pwd = getpass("ParaBank password [demo]: ") or "demo"
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        login(driver, user, pwd)
        log("Logged in to ParaBank", f"user '{user}'")
        open_form(driver)
        baseline = read_form(driver)
        log("Opened Update Contact Info (READ)", f"Baseline values: {baseline}")
        shot(driver, "T00_baseline_form")

        for cid, heur, desc, over, expect in build_cases():
            if time.time() - START >= TIME_BOX_SECONDS:
                log("TIME-BOX REACHED", "45 minutes used - stopping session as per charter")
                break
            open_form(driver)
            values = dict(baseline)
            values.update(over)
            fill_form(driver, values)
            verdict, detail = submit_and_read(driver)
            flag = ((expect == "reject" and verdict in ("ACCEPTED", "SERVER ERROR"))
                    or (expect == "accept" and verdict != "ACCEPTED")
                    or verdict == "SERVER ERROR")
            log(f"{cid} [{heur}] {desc}", f"{verdict}: {detail} (expected: {expect})", flag)
            shot(driver, f"{cid}_{desc}")

        # CRUD - READ after UPDATE
        if time.time() - START < TIME_BOX_SECONDS:
            open_form(driver)
            v = dict(baseline)
            v.update({"city": "Lahore", "zip": "54000"})
            fill_form(driver, v)
            verdict, _ = submit_and_read(driver)
            open_form(driver)
            now = read_form(driver)
            ok = now["city"] == "Lahore" and now["zip"] == "54000"
            log("CRUD-Read: update city/zip then reopen form", f"{verdict}; saved values match: {ok}", not ok)
            shot(driver, "CRUD_read_after_update")

        # INTERRUPT 1 - leave form half-typed, come back
        if time.time() - START < TIME_BOX_SECONDS:
            open_form(driver)
            fill_form(driver, {"first": "HALF-TYPED"})
            driver.find_element(By.LINK_TEXT, "Accounts Overview").click()
            time.sleep(1)
            open_form(driver)
            kept = read_form(driver)["first"]
            log("Interrupt: type name, leave page, return", f"Field now shows '{kept}' (unsaved text should NOT persist)",
                kept == "HALF-TYPED")
            shot(driver, "INT1_leave_and_return")

        # INTERRUPT 2 - submit then back / forward / refresh
        if time.time() - START < TIME_BOX_SECONDS:
            open_form(driver)
            fill_form(driver, baseline)
            submit_and_read(driver)
            driver.back(); time.sleep(1)
            driver.forward(); time.sleep(1)
            driver.refresh(); time.sleep(1.5)
            try:
                a = driver.switch_to.alert
                msg = f"Browser alert: {a.text}"
                a.dismiss()
            except NoAlertPresentException:
                msg = "No alert; page recovered"
            log("Interrupt: submit, then back / forward / refresh", f"{msg}; title='{driver.title}'")
            shot(driver, "INT2_back_forward_refresh")

        # Restore the profile so the account is left clean
        open_form(driver)
        fill_form(driver, baseline)
        verdict, _ = submit_and_read(driver)
        log("Cleanup: restore baseline profile", verdict)
    except TimeoutException as e:
        log("SCRIPT STOPPED", f"Timeout waiting for page element: {e.msg}")
    finally:
        driver.quit()
        end = datetime.now()
        header = [
            "LAB 05 - TASK 02 : EXPLORATORY SESSION NOTES (Update Contact Info)",
            f"Session started : {datetime.fromtimestamp(START):%Y-%m-%d %H:%M:%S}",
            f"Session ended   : {end:%Y-%m-%d %H:%M:%S}",
            f"Time-box        : 45 minutes   | Elapsed: {stamp()}",
            "=" * 70,
            "Format: [mm:ss] Action | Observation",
            "",
        ]
        flagged = sum("POSSIBLE BUG" in n for n in notes)
        footer = ["", "=" * 70, f"Total notes: {len(notes)} | Possible bugs to verify manually: {flagged}"]
        (RESULTS / "exercise4_result.txt").write_text("\n".join(header + notes + footer) + "\n", encoding="utf-8")
        print(f"\nSaved {RESULTS / 'exercise4_result.txt'}")


if __name__ == "__main__":
    main()
