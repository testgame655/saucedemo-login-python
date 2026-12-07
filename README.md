# SauceDemo Login Automation Tests

Automation testing assignment — test cases for the login page of
[SauceDemo](https://www.saucedemo.com), written with Selenium (Python) + pytest.

## Test Cases

I used an AI tool to help me think through test cases for the login functionality.
I gave it the requirement ("generate 5 test cases for login") and it gave me a good
starting list — happy path, wrong credentials, empty fields, locked account etc.
I then went through each one, checked it against the actual site, and picked the
ones worth automating.

| # | Test Case | Steps | Expected Result | Automated? |
|---|-----------|-------|-----------------|------------|
| TC-01 | Valid login | 1. Open saucedemo.com<br>2. Enter `standard_user` / `secret_sauce`<br>3. Click Login | Redirects to `/inventory.html`, product list visible | Yes |
| TC-02 | Invalid credentials | 1. Open login page<br>2. `standard_user` / `wrong_password`<br>3. Click Login | Error: "Username and password do not match any user in this database", stays on login page | Yes |
| TC-03 | Empty password | 1. Open login page<br>2. `standard_user`, password blank<br>3. Click Login | Error: "Password is required" | Yes |
| TC-04 | Locked-out user | 1. Open login page<br>2. `locked_out_user` / `secret_sauce`<br>3. Click Login | Error: "Sorry, this user has been locked out" | Yes |
| TC-05 | Login then logout | 1. Login as `standard_user`<br>2. Menu → Log out<br>3. Check login page again | Back on login page, can login again | No (manual) |

The AI mainly helped with coverage — I wouldn't have thought of the locked-out
user case on my own. The code I wrote myself; I just used the AI output as the
basis for what to test and what results to expect.

## Project Structure

```
saucedemo-login-python/
├── requirements.txt              # selenium + pytest
├── demo_login_slow.py            # slow walkthrough script, for demos only
├── pages/
│   └── login_page.py             # page object - all locators and actions here
├── tests/
│   ├── conftest.py               # fixtures: browser setup/teardown
│   └── test_login.py             # the actual test cases (TC-01 to TC-04)
└── drivers/
    └── msedgedriver.exe          # EdgeDriver matching installed Edge version
```

`login_page.py` keeps all the locators (`#user-name`, `#password`, `#login-button`,
error banner, product grid) and the wait logic in one place, so the test file
only contains test steps and assertions — much easier to read and maintain.

`conftest.py` gives every test a fresh browser window and closes it after.
There's also a small pause before closing (default 3 sec) so you can actually
see the final page — set `PAUSE` env var to change it.

## Prerequisites

- Python 3.10 or above
- Microsoft Edge (or Chrome) installed
- `drivers/msedgedriver.exe` is already included — it should match your Edge
  version. If Edge updates and it stops working, download the matching driver
  from `https://msedgedriver.microsoft.com/LATEST_RELEASE_<version>_WINDOWS`.

## How to Run

```bash
cd saucedemo-login-python
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
pytest -v
```

You should see `4 passed`. To run just one test:

```bash
pytest tests/test_login.py::TestLogin::test_valid_login_redirects_to_products_page -v
```

For a slow-motion walkthrough of the login flow (useful for demos):

```bash
python demo_login_slow.py
```

## Tech Used

- Selenium WebDriver 4.25 (Python)
- pytest 8.3
- Page Object pattern
