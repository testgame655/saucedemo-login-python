# SauceDemo Login Automation Tests

This project is based on automating the login functionality of [SauceDemo](https://www.saucedemo.com) using Selenium WebDriver with Python and pytest.

I built this project to get some hands-on practice with browser automation and understand how Selenium tests are written and organized.

I started with the basic login scenarios, including valid credentials, invalid credentials, empty password and locked-out users. I checked these scenarios on the actual website before adding them to the automated test suite.

## Test Cases

| # | Test Case | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-01 | Valid Login | Enter `standard_user` and `secret_sauce`, then click Login. | Redirects to the inventory page and displays the product list. | Automated |
| TC-02 | Invalid Credentials | Enter `standard_user` with an incorrect password. | Displays an error message and stays on the login page. | Automated |
| TC-03 | Empty Password | Enter a username and leave the password field empty. | Displays the message "Password is required". | Automated |
| TC-04 | Locked Out User | Enter `locked_out_user` and `secret_sauce`. | Displays a locked-out user error message. | Automated |
| TC-05 | Login and Logout | Login with valid credentials, open the menu and click Logout. | Redirects back to the login page. | Manual |

### How I Came Up With the Test Cases

For this assignment I used an AI assistant to help me think through test scenarios for the login page. I gave it the requirement and it suggested a list of cases — valid login, wrong password, empty fields, locked account and so on.

I didn't take the list as-is though. I went through each suggested case, checked it manually on the website, and decided which ones were worth automating. The AI helped mostly with coverage — for example the locked-out user scenario wasn't something I would have thought of by myself. The actual test code and the expected results I verified myself on the site.

## Project Structure

```text
saucedemo-login-python/
│
├── requirements.txt
├── demo_login_slow.py
│
├── pages/
│   └── login_page.py
│
├── tests/
│   ├── conftest.py
│   └── test_login.py
│
└── drivers/
    └── msedgedriver.exe
```

### Files Overview

**login_page.py**

Contains the login page locators and methods used to interact with the username field, password field, login button and error messages.

**conftest.py**

Contains pytest fixtures for browser setup and teardown. Each test gets a fresh browser session, which helps keep the test cases independent.

**test_login.py**

Contains the actual automated test cases and assertions for verifying login behavior.

**demo_login_slow.py**

A separate script that runs the login process slowly. I included it to make the browser interactions easier to follow during a demonstration.

**requirements.txt**

Contains the Python dependencies required to run the project.

### Why I Used Page Object Model

I kept the page elements and browser actions in a separate Python file instead of writing everything directly inside the test cases.

This makes the test file easier to read because it mainly contains the test steps and assertions.

It also helps when a locator needs to be changed. I can update it in the page class without changing every test case.

## Prerequisites

Make sure you have the following installed:

- Python 3.10 or above
- Microsoft Edge or Google Chrome
- pip
- Compatible browser driver

This project currently includes `msedgedriver.exe`. Its version should match the installed Microsoft Edge browser.

If Edge gets updated and the driver stops working, download the matching version from the [Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/) page.

## How to Run

Clone the repository and open the project folder.

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment

For Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the test cases

```bash
pytest -v
```

Expected result:

```text
4 passed
```

### Run a Single Test

To execute only the valid login test:

```bash
pytest tests/test_login.py::TestLogin::test_valid_login_redirects_to_products_page -v
```

## Test Execution

I ran the automated tests locally using pytest.

The four automated login scenarios passed during my test run. The logout scenario is currently tested manually and is not included in the automated test count.

## Slow Login Demo

I also added a separate script to demonstrate the login process step by step.

Run it using:

```bash
python demo_login_slow.py
```

## Technologies Used

- Python 3.10+
- Selenium WebDriver 4.25
- pytest 8.3
- Microsoft Edge
- Page Object Model (POM)

## What I Learned

While working on this project, I got practical experience with:

- Locating web elements using Selenium.
- Automating login functionality.
- Writing test cases using pytest.
- Using assertions to verify expected results.
- Managing browser sessions with pytest fixtures.
- Organizing automation code using the Page Object Model.
- Testing different login scenarios.

## Future Improvements

I would like to extend this project by adding:

- Automated logout testing.
- More negative login scenarios.
- HTML test reports using pytest.
- Screenshot capture when a test fails.
- Automated test execution using GitHub Actions.

This is a small automation practice project, and I plan to build on it as I learn more about Selenium and test automation.