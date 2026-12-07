# AI-Assisted Test Case Builder + Script Execution (Python)

Automation testing assignment: AI-generated test cases for the **login functionality** of
[Sauce Demo](https://www.saucedemo.com), with 4 of them automated using **Selenium (Python)**,
pytest, and a Page Object class.

## How AI Helped Test Design

I used an AI assistant to turn the requirement ("generate 5 test cases for login functionality")
into a structured test suite. The AI helped in three ways:

1. **Requirement analysis** — it identified the key user journeys on the login page: happy path,
   invalid credentials, empty/missing fields, and special account states exposed by the demo site
   (locked-out user).
2. **Boundary/negative-case coverage** — beyond the obvious "valid login" case, it suggested
   negative scenarios (wrong password, empty password, locked account) that a manual tester might
   miss on first pass.
3. **Expected-result drafting** — it produced precise expected outcomes (URL change, error-banner
   text, absence of the product grid), which were then used directly as assertions in the code.

The AI generated *test design* (cases and expectations); the automation code was written and
reviewed by a human following the Page Object pattern, so the deliverable is AI-assisted test
design rather than blindly AI-generated code.

## AI-Generated Test Cases (Login Functionality)

| # | Test Case | Steps | Expected Result | Automated? |
|---|-----------|-------|-----------------|------------|
| TC-01 | Valid login | 1. Open https://www.saucedemo.com<br>2. Enter `standard_user` / `secret_sauce`<br>3. Click Login | Redirected to `/inventory.html`; product list is displayed | Yes |
| TC-02 | Invalid credentials | 1. Open login page<br>2. Enter `standard_user` / `wrong_password`<br>3. Click Login | Error banner shown: "Username and password do not match any user in this database"; stays on login page | Yes |
| TC-03 | Empty password | 1. Open login page<br>2. Enter `standard_user`, leave password empty<br>3. Click Login | Error banner shown: "Password is required" | Yes |
| TC-04 | Locked-out user | 1. Open login page<br>2. Enter `locked_out_user` / `secret_sauce`<br>3. Click Login | Error banner shown: "Sorry, this user has been locked out" | Yes |
| TC-05 | Login → logout cycle | 1. Log in as `standard_user`<br>2. Click the menu button → Log out<br>3. Verify back on login page | User is returned to the login page and can log in again | No (manual) |

## Project Structure

```
saucedemo-login-python/
├── requirements.txt                    # selenium, pytest
├── demo_login_slow.py                  # Slow-motion walkthrough script (demo only)
├── pages/
│   └── login_page.py                   # Page Object: locators + login actions
├── tests/
│   ├── conftest.py                     # pytest fixtures: driver, login_page
│   └── test_login.py                   # Tests for TC-01 … TC-04
└── drivers/
    └── msedgedriver.exe                # EdgeDriver matching your Edge version
```

- `LoginPage` encapsulates all locators (`#user-name`, `#password`, `#login-button`,
  `[data-test='error']`, `.inventory_list`) and explicit waits (`WebDriverWait`),
  keeping tests readable.
- `conftest.py` fixtures give every test a fresh browser (`driver`) and an opened login page
  (`login_page`); the browser is closed automatically after each test.

## Prerequisites

- Python 3.10+
- Microsoft Edge or Google Chrome installed
- `drivers/msedgedriver.exe` (EdgeDriver matching your Edge version) — included in this repo.
  To update it, download the matching build from
  `https://msedgedriver.microsoft.com/LATEST_RELEASE_<edge-major-version>_WINDOWS` and replace
  the file. Without it, Selenium Manager will try to download a driver automatically.

## Execution Steps

```bash
cd saucedemo-login-python
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
pytest -v
```

Expected output: `4 passed`.

To run a single test:

```bash
pytest tests/test_login.py::TestLogin::test_valid_login_redirects_to_products_page -v
```

To watch the login flow step-by-step in the browser (demo purposes):

```bash
python demo_login_slow.py
```

Note: after each test, the browser stays open briefly on the final page before closing.
The pause defaults to 3 seconds and can be changed with the `PAUSE` environment variable,
e.g. `PAUSE=10 pytest -v` (bash) or `$env:PAUSE=10; pytest -v` (PowerShell).

## Tech Stack

- Selenium WebDriver 4.25 (Python)
- pytest 8.3
- Page Object pattern
