# W1 Day-2 — Scenario Sheet (SauceDemo)

## Objective

Prepare positive, negative, and boundary test scenarios for a demo e-commerce website.

- **Application under test:** SauceDemo (Swag Labs)
- **URL:** https://www.saucedemo.com/
- **Testing type:** Manual, black-box functional testing
- **Scope:** Login, product inventory, cart, and checkout
- **Scenario count:** 11 (4 positive, 4 negative, 3 boundary)

SauceDemo is a practice shopping application. Use only its published/demo test accounts and fictional checkout details. Do not enter real personal or payment information.

## Scenario sheet

| Scenario ID | Type | Module | Scenario / Test objective | Expected result | Execution status |
|---|---|---|---|---|---|
| SD-P01 | Positive | Login | Log in using the valid standard demo account. | Login succeeds and the inventory/products page is displayed. | Not executed |
| SD-P02 | Positive | Cart | Add one product to the cart. | The selected product is added, the button changes to Remove, and the cart badge shows 1. | Not executed |
| SD-P03 | Positive | Cart | Add two different products and open the cart. | The cart contains exactly the two selected products, with matching names and prices; the badge shows 2. | Not executed |
| SD-P04 | Positive | Checkout | Complete checkout with valid demo first name, last name, and postal code after adding a product. | Checkout completes and the order confirmation page/message is displayed. | Not executed |
| SD-N01 | Negative | Login | Enter an invalid username with an otherwise valid demo password. | Login is rejected, an error message is displayed, and the inventory page is not opened. | Not executed |
| SD-N02 | Negative | Login | Enter a valid username with an incorrect password. | Login is rejected and an error message is displayed. | Not executed |
| SD-N03 | Negative | Login | Attempt login using the locked-out demo account. | Access is denied and the locked-out error message is displayed. | Not executed |
| SD-N04 | Negative | Checkout | On the checkout information page, submit with each required field missing in turn (first name, last name, and postal code). | The form does not proceed; a validation message identifies the missing required field. | Not executed |
| SD-B01 | Boundary | Cart / Checkout | Attempt to proceed to checkout with the minimum possible cart size: zero items. | An order should not be completed with no products. Record the actual application behaviour; raise a defect if an empty order can be submitted. | Not executed |
| SD-B02 | Boundary | Cart / Checkout | Add exactly one product (minimum non-empty cart) and complete checkout. | Exactly one product is shown in the order summary and the subtotal matches that product's displayed price. | Not executed |
| SD-B03 | Boundary | Inventory / Cart | Add every product currently displayed in the inventory list (maximum available selection for this catalogue) to the cart. | Every listed product appears once in the cart; the cart badge and order summary count match the number selected. | Not executed |

## Test data guidance

- Use the demo account credentials shown by the application or provided by the trainer.
- Use fictional checkout details, for example: First name: Test; Last name: User; Postal code: 600001.
- Do not use real personal details or payment information.
- Reset the session/cart between independent scenarios so one test does not affect another.

## Review checklist

- [x] At least 8 scenarios are documented (11 provided).
- [x] Positive scenarios are included.
- [x] Negative scenarios are included.
- [x] Boundary scenarios are included.
- [x] Each scenario has an expected result.
- [ ] Scenarios reviewed by trainer/peer.
- [ ] Scenarios manually executed and actual results recorded.

## Review and execution record

| Review / execution field | Value |
|---|---|
| Prepared by | Learner |
| Reviewer | Pending |
| Review date | Pending |
| Execution date | Pending |
| Overall result | Not executed — scenario design only |

## Notes

This file is a scenario design sheet, not an execution report. Update the execution status and record actual results only after manually checking each scenario on the application. If actual behaviour differs from the expected result, capture evidence and report the issue rather than changing the expected result merely to match the application.
