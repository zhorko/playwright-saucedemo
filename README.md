# playwright-saucedemo

[![Tests](https://github.com/zhorko/playwright-saucedemo/actions/workflows/tests.yml/badge.svg)](https://github.com/zhorko/playwright-saucedemo/actions/workflows/tests.yml)

Practice project for learning Playwright with Python: automated UI tests for [saucedemo.com](https://www.saucedemo.com)

## What is tested

- successful login
- the three login errors:
    - wrong password
    - missing username
    - locked-out user 
- add-to-cart flow

## Features

- Page Object Model
- Logged-in fixture
- Parametrized input
- 3 Browser engines
    - Chromium
    - Firefox
    - WebKit (Safari's engine) 
- Parallel runs on xdist
- Traces and screenshots on failure
- CI on Github Actions

## Tech stack

| Tool | Version |
|---|---|
| Python | 3.13 |
| playwright | 1.65.3 |
| pytest | 9.2.0 |
| pytest-playwright | 0.10.0 |
| pytest-xdist | 3.9.0 |

## Project structure

```
pages/                          # Page Object Models
tests/                          # test cases

tests/conftest.py               # pytest fixture
pytest.ini                      # default arguments: 3 browsers, trace/screenshots on failure, 4 parallel workers
.github/workflows/tests.yml     # CI with GitHub Actions
requirements.txt                # requirements for dependencies
```

## How to run

```
git clone https://github.com/zhorko/playwright-saucedemo
cd playwright-saucedemo
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install
python -m pytest 
```

## Debugging

This projects has enabled traces and screenshots on failure. 

To review screenshots on failure go to test-results/

To review traces run this command:
```
python -m playwright show-trace test-results/<failed test folder>/trace.zip.
```