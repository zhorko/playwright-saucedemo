# playwright-saucedemo

[![Tests](https://github.com/zhorko/playwright-saucedemo/actions/workflows/tests.yml/badge.svg)](https://github.com/zhorko/playwright-saucedemo/actions/workflows/tests.yml)

Practice project for Playwright and Python

## What is tested

- successful login
- the three login errors
- att-to-cart flow

## Features

- Page Object Model
- Logged-in fixture
- Parametrized input
- 3 Browser engines
- Parallel runs on xdist
- Traces and screenshots on failure
- CI on Github Actions

## Tech stack

| Tool | Version |
|---|---|
| Python | 3.13 |
| playwright | 1.65.3 |
| pytest | 9.2.0 |
| pytest-xdist | 3.9.0 |

## Project structure

```
pages/          # Page Object Models
tests/          # test cases
```

## How to run

```

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install
python pytest 
```