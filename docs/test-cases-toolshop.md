# 🎫 Task: E2E Test Automation — Toolshop (practicesoftwaretesting.com)

**Type:** E2E Test Automation
**Application:** Toolshop — demo e-commerce
**Environment:** https://practicesoftwaretesting.com
**Requester:** P.O. / Product Team

## Context

We need automated end-to-end coverage for Toolshop's complete purchase journey: registration, login, catalog navigation, cart, and checkout. The goal is to have a reliable suite running in a CI pipeline on every push, serving as a safety net for future application changes.

## User Stories

**US01 — Registration**
> As a visitor, I want to create an account so that I can make purchases and track my orders.

**US02 — Login**
> As a registered user, I want to log in with my email and password to access my account.

**US03 — Catalog search and navigation**
> As a visitor, I want to search, filter, and sort products so that I can find what I am looking for quickly.

**US04 — Shopping cart**
> As a user, I want to add, update, and remove products from the cart so that I can build my order before completing the purchase.

**US05 — Checkout**
> As a user with items in the cart, I want to complete the purchase by providing a delivery address and payment details so that I can receive an order confirmation.

---

## Test Cases

### Registration

| ID | Title | Precondition | Steps | Expected Result | Priority |
|----|-------|--------------|-------|-----------------|----------|
| CAD-01 | Registration with valid data | Email has not been used yet | 1. Access the registration page<br>2. Fill in all required fields with valid data<br>3. Submit the form | Account created; user is redirected to login or the logged-in area | High |
| CAD-02 | Registration with an existing email | Email has already been registered | 1. Access the registration page<br>2. Fill in the form with an existing email<br>3. Submit the form | Error message indicating that the email is already in use | High |
| CAD-03 | Registration with required fields empty | — | 1. Access the registration page<br>2. Leave required fields blank<br>3. Attempt to submit | Required-field validation is displayed; the form is not submitted | Medium |

### Login

| ID | Title | Precondition | Steps | Expected Result | Priority |
|----|-------|--------------|-------|-----------------|----------|
| LOGIN-01 | Login with valid credentials | A registered user exists | 1. Access the login page<br>2. Fill in a valid email and password<br>3. Click "Sign in" | User is redirected to the logged-in area (account/profile) | High |
| LOGIN-02 | Login with an incorrect password | A registered user exists | 1. Access the login page<br>2. Fill in a valid email and an incorrect password<br>3. Click "Sign in" | Error message is displayed; user remains on the login page | High |
| LOGIN-03 | Login with an unregistered email | — | 1. Access the login page<br>2. Fill in an unregistered email and any password<br>3. Click "Sign in" | Error message is displayed | High |
| LOGIN-04 | Login attempt with empty fields | — | 1. Access the login page<br>2. Leave the email and password blank<br>3. Click "Sign in" | Required-field validation is displayed; no login request is sent | Medium |

### Catalog

| ID | Title | Precondition | Steps | Expected Result | Priority |
|----|-------|--------------|-------|-----------------|----------|
| CAT-01 | Search for an existing product | — | 1. Access the home page<br>2. Search for an existing product (e.g., "hammer")<br>3. Confirm the search | At least one matching product is displayed in the list | High |
| CAT-02 | Search for a nonexistent product | — | 1. Access the home page<br>2. Search for a nonexistent term (e.g., "xyznotfound")<br>3. Confirm the search | A "no results found" message is displayed; no products are listed | High |
| CAT-03 | Filter by category | Catalog has multiple categories | 1. Access the home page<br>2. Select a category in the filter | All displayed products belong to the selected category (the list does not display each product's category, so verification uses a category whose name appears in product names, e.g., "Hammer") | Medium |
| CAT-04 | Sort by price | Catalog has multiple products | 1. Access the home page<br>2. Select the "lowest price" sort option | Products are displayed in ascending price order | Medium |
| CAT-05 | Consistency between the list and product details | Catalog has at least one product | 1. Open the product list<br>2. Note a product's name and price<br>3. Click the product to open its details | The name and price on the details page match those displayed in the list | Medium |

### Cart

| ID | Title | Precondition | Steps | Expected Result | Priority |
|----|-------|--------------|-------|-----------------|----------|
| CART-01 | Add a product to the cart | Product is available in the catalog | 1. Open a product<br>2. Click "Add to cart" | Item appears in the cart with quantity 1 | High |
| CART-02 | Add the same product twice | Product is already in the cart | 1. Add a product to the cart<br>2. Add the same product again | Item quantity increases to 2; no duplicate row is created | High |
| CART-03 | Update an item's quantity | Item is already in the cart | 1. Open the cart<br>2. Change an item's quantity to a new value | Cart total is recalculated correctly based on the new quantity | High |
| CART-04 | Remove an item from the cart | Item is already in the cart | 1. Open the cart<br>2. Click remove on an item | Item disappears from the list; total is recalculated | High |
| CART-05 | Empty cart state | Cart has no items | 1. Access the cart without adding any products | No item, total, or proceed button is displayed; no error or blank screen appears (the rest of the layout remains normal). Note: observed real behavior — the application does not display an "empty cart" message when loading an already empty page, only when the last item is removed interactively | Low |

### Checkout

| ID | Title | Precondition | Steps | Expected Result | Priority |
|----|-------|--------------|-------|-----------------|----------|
| CHK-01 | Successful complete checkout (logged-in user) | Logged-in user has an item in the cart | 1. Go to the cart<br>2. Proceed to checkout<br>3. Fill in the delivery address<br>4. Fill in the payment method<br>5. Confirm the order | Confirmation page is displayed with the order number/summary | High |
| CHK-02 | Checkout with no items in the cart | Cart is empty; user is logged in | 1. Attempt to access checkout directly | User is blocked: no item, total, or proceed button is displayed (no message or redirect) | High |
| CHK-03 | Checkout with an incomplete address | Logged-in user has an item in the cart | 1. Go to the cart<br>2. Proceed to checkout<br>3. Leave a required address field empty<br>4. Attempt to proceed | Required-field validation is displayed; checkout does not proceed | Medium |
| CHK-04 | Checkout while logged out | Item is in the cart; user is logged out | 1. Add an item to the cart without logging in<br>2. Attempt to proceed to checkout | User is directed to login/registration before completing the purchase | Medium |
| CHK-05 | Order summary reflects the cart items | Logged-in user has 2+ distinct items in the cart | 1. Go to the checkout summary step | Items, quantities, and total in the summary exactly match the cart | High |

---

## General Acceptance Criteria

- All tests run through `pytest` without manual intervention, both locally and in CI.
- Tests follow the Page Object Model pattern, with classes in `pages/` inheriting from `BasePage`.
- Page Object class, method, and variable names are in Portuguese.
- No test depends on the execution order of other tests (isolation) — each test creates its own state (e.g., a new user through dynamic test data when applicable).
- Negative tests (CAD-02, CAD-03, LOGIN-02, LOGIN-03, LOGIN-04, CAT-02, CHK-02, CHK-03) explicitly validate the error message/behavior and never rely only on a timeout.
- Tests marked with `@pytest.mark.smoke` cover the happy path of each flow (CAD-01, LOGIN-01, CAT-01, CART-01, CHK-01) so they can run quickly in CI on every push.
- The CI pipeline (GitHub Actions) runs the complete suite and publishes the execution report as an artifact.
- The repository README documents the project goal, stack, how to run locally, how to run in CI, and folder structure.
