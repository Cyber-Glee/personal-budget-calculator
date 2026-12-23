# Personal Budget Calculator

A small Python web application for understanding monthly spending and savings allocations, based on a Software Engineering course team project at Middle Georgia State University.

**Portfolio prototype (December 2026):** The original November 2026 academic review package documented stakeholder requirements and 20 written test specifications; it did not contain runnable software. This implementation, browser interface, executable tests and new documentation are an AI-assisted portfolio extension, not evidence that the course team delivered or approved this implementation. Gleanna Walker was one of the requirements engineers. Team attribution and any code publication permissions should be confirmed before public sharing.

## Quick start

Requires Python 3.10+; no third-party packages, database, accounts or API keys.

1. Extract the project ZIP.
2. Open a terminal inside `personal-budget-calculator`.
3. Run `python app.py` (or `python3 app.py` on macOS/Linux; `py app.py` on Windows).
4. Open **http://127.0.0.1:8000** in a browser.
5. Choose **Load sample figures** to see the example. Press Ctrl+C in the terminal to stop the server.

If port 8000 is in use, run `python app.py --port 8001` and open http://127.0.0.1:8001.

## What it does

- Accepts monthly income and eight categories: housing, utilities, groceries, transportation, entertainment, debt, savings and miscellaneous.
- Adds all eight allocations and subtracts the total from income.
- Allows the user to choose either total expenses or remaining budget.
- Accepts zero, preserves negative balances and rejects invalid amounts with field-level messages.
- Uses exact decimal arithmetic for money. The prototype accepts up to nine whole-dollar digits and two decimal places.
- Displays an allocation breakdown and a status for the entered budget.

### Example

| Monthly figure | Amount |
|---|---:|
| Income | $4,000.00 |
| Housing | $1,200.00 |
| Utilities | $250.00 |
| Groceries | $400.00 |
| Transportation | $300.00 |
| Entertainment | $150.00 |
| Debt | $200.00 |
| Savings | $300.00 |
| Miscellaneous | $100.00 |
| **Total allocations** | **$2,900.00** |
| **Remaining budget** | **$1,100.00** |

All example amounts are fictional, not personal financial data.

## Design

```text
Browser form
    │ HTTP POST: income, 8 amounts, result choice
    ▼
app.py  ── validates submission and handles errors
    │
    ▼
budget.py  ── Decimal amounts → BudgetResult
    │
    ▼
app.py + web/index.html  ── render labeled result
```

Business logic is deliberately separate from the presentation layer, so calculation functions can be tested independently and reused. The browser form is server-rendered with HTML and CSS; no JavaScript framework is required. The server binds only to localhost, does not store entries, and is intended for a local demonstration, not production deployment.

## Run the automated tests

```sh
python -m unittest discover -s tests -v
```

The suite contains 14 calculation/validation tests and 6 HTTP/form behavior tests. It checks the correct amount, category integrity, decimal precision, over-budget and balanced cases, validation, corrected entries, both result choices and escaping of user input. All 20 passed in Python 3.12 when this package was prepared. See [test results](docs/test-results.txt).

## Project structure

```text
personal-budget-calculator/
├── README.md
├── app.py                  # local HTTP server and form rendering
├── budget.py               # calculations and input validation
├── web/index.html          # responsive browser interface
├── tests/
│   ├── test_budget.py      # unit tests
│   └── test_web.py         # real HTTP integration tests
└── docs/
    ├── requirements.md    # requirements / test traceability
    ├── interview-guide.md  # demo, resume and interview preparation
    └── test-results.txt   # executed test log
```

## Limitations and next steps

No bank sync, persistent storage, authentication or multi-user support. This is not a production financial system. The draft academic requirements left stakeholder approvals, interface style, rounding and invalid-selection behavior open. The prototype makes explicit decisions, listed in the requirements notes. Future enhancements might include month-to-month storage, CSV import/export, charts and accessible browser testing. They are not implemented today.

## Academic context

The original academic work was completed in a group setting; this standalone extension was prepared afterward with AI assistance. The original files are preserved separately and were not overwritten. Before publishing, review course and team policies, verify individual contributions and ensure you can explain the new code and decisions accurately.
