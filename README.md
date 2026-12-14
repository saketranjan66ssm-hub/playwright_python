# Playwright Browser Search Test

A small Python Playwright script that opens Microsoft Edge, searches Amazon.in for
`saket`, waits 100 seconds, and closes the browser.

## Requirements

- Python 3
- Microsoft Edge installed
- Internet access

## Setup

From PowerShell in this project folder, create a virtual environment and install
Playwright:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install playwright
```

## Run

```powershell
.\.venv\Scripts\python.exe .\search_google.py
```

The script uses the installed Microsoft Edge browser. The search test passes
when the resulting Amazon.in URL contains the `saket` search query. It writes
the result to `test_report.html` in this folder, including either `PASS` or
`FAIL` and execution details.
