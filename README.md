End-to-end UI test suite for Toolshop, a public demo e-commerce application, built with Python, Playwright and pytest using the Page Object Model. Part of it has been human built from scratch and part of it has been built by LLM and human reviewed.

This repository contains only the test automation. The application under test is a third-party site.

Note on language: code identifiers (classes, methods, variables, test names) and the test case document are written in Portuguese.

Highlights
21 automated tests covering the shopping journey: sign-up, login, catalog, cart and checkout
Page Object Model, with one class per page
Test isolation: each test gets a fresh browser context
Dynamic test data: tests that need an account register a new one with a unique email
Positive and negative scenarios
Full-page screenshots captured automatically on failure
GitHub Actions pipeline that runs the suite headless and publishes a JUnit report
Tech stack
Tool	Purpose
Python 3.12	Language (version used in CI)
Playwright	Browser automation (Chromium)
pytest	Test runner and fixtures
pytest-html	HTML reports
python-slugify	Safe file names for screenshots
GitHub Actions	Continuous integration
Test coverage
Feature	Tests	What is verified
Sign-up	3	Valid registration, already registered email, missing required fields
Login	4	Valid credentials, wrong password, unknown email, empty fields
Catalog	5	Search with and without results, category filter, price sorting, consistency between list and product page
Cart	4	Add the same product twice, update quantity, remove an item, empty cart
Checkout	5	Complete order, empty cart, incomplete address, guest user, cart totals

User stories, test cases, priorities and acceptance criteria are documented in docs/test-cases-toolshop.md (in Portuguese).

Project structure
.
├── .github/workflows/testes.yml   # CI pipeline
├── pages/                         # Page Objects
│   ├── pagina_cadastro.py         # Sign-up
│   ├── pagina_login.py            # Login
│   ├── pagina_catalogo.py         # Catalog, search, filters
│   ├── pagina_carrinho.py         # Cart (extends catalog)
│   └── pagina_checkout.py         # Checkout (extends cart)
├── tests/                         # One test module per feature
│   ├── test_cadastro.py
│   ├── test_login.py
│   ├── test_catalogo.py
│   ├── test_carrinho.py
│   └── test_checkout.py
├── conftest.py                    # Fixtures and failure hooks
├── docs/
│   └── test-cases-toolshop.md     # Test specification
└── requirements.txt
Getting started
Prerequisites
Python 3.12
Git
Installation
bash
git clone https://github.com/higmenezes/PythonProjectToolShop.git
cd PythonProjectToolShop

python -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

pip install -r requirements.txt
python -m playwright install chromium
Running the tests
bash
pytest                                  # full suite
pytest tests/test_login.py              # one feature
pytest tests/test_login.py::test_pagina_login_senha_incorreta   # one test

The browser runs in headed mode by default. To run headless:

bash
HEADLESS=true pytest                    # macOS / Linux
powershell
$env:HEADLESS="true"; pytest            # Windows PowerShell

To generate an HTML report:

bash
pytest --html=relatorio/report.html --self-contained-html

Screenshots of failed tests are saved to relatorio/screenshots/.

Fixtures

Defined in conftest.py:

Fixture	Scope	Description
navegador	session	Launches a single Chromium instance for the whole run
page	function	Creates an isolated browser context and page for each test
novo_usuario	function	Registers a new account and returns its credentials
usuario_logado	function	Registers a new account and logs in
Continuous integration

The workflow runs on every push and pull request to master, and can also be triggered manually. It:

Sets up Python 3.12 and installs the dependencies
Installs Chromium
Checks that the target site is reachable
Runs the suite in headless mode
Uploads the relatorio/ folder (JUnit report and failure screenshots) as an artifact, even when tests fail
Known limitations
The tests run against a live public site, so changes to its content or availability can cause failures.
The site is behind Cloudflare, which may challenge automated browsers. In headless mode, a custom user agent is set to reduce this.
Assertions rely on the English UI messages of the application.
Possible improvements
Replace fixed waits (wait_for_timeout) with web-first assertions
Introduce a shared BasePage class
Add a smoke marker for a quick happy-path run

Author: Higson Menezes
