from datetime import datetime
from html import escape
from pathlib import Path
import time
from urllib.parse import parse_qs, urlparse

from playwright.sync_api import sync_playwright


report_path = Path(__file__).with_name("test_report.html")
status = "FAIL"
details = "Test did not complete."

try:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, channel="msedge")
        try:
            page = browser.new_page()
            page.goto("https://www.amazon.in")

            search_box = page.locator("#twotabsearchtextbox").first
            search_box.fill("saket")
            search_box.press("Enter")
            page.wait_for_load_state("domcontentloaded")

            query = parse_qs(urlparse(page.url).query).get("k", [])
            if "saket" not in query:
                raise AssertionError(f"Expected Amazon search for 'saket', got URL: {page.url}")

            status = "PASS"
            details = f"Amazon.in search for 'saket' completed in Microsoft Edge. URL: {page.url}"
            time.sleep(100)
        finally:
            browser.close()
except Exception as error:
    details = f"{type(error).__name__}: {error}"
    raise
finally:
    report_path.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Playwright Test Report</title>
</head>
<body>
  <h1>Playwright Test Report</h1>
  <table>
    <tr><th>Test case</th><td>Search Amazon.in for 'saket' in Microsoft Edge</td></tr>
    <tr><th>Result</th><td>{escape(status)}</td></tr>
    <tr><th>Details</th><td>{escape(details)}</td></tr>
    <tr><th>Executed</th><td>{escape(datetime.now().astimezone().isoformat(timespec="seconds"))}</td></tr>
  </table>
</body>
</html>
""",
        encoding="utf-8",
    )
