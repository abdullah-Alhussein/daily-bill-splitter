# Requirements Document — Daily Bill Splitter

## 1. Problem Statement
A simple Python tool that helps friends or family split a restaurant or trip bill accurately, calculating discounts and taxes and printing a clear summary of each person's share.

## 2. Functional Requirements
- **FR-01:** Prompt the user to enter the base bill amount (before discount and tax).
- **FR-02:** Allow entering a discount percentage (%) and a tax percentage (%), accepting `0` for either.
- **FR-03:** Allow choosing the splitting mode:
  - **Mode A:** Equal split across a given number of people.
  - **Mode B:** Itemized split based on each person's order (name and order amount per person).
- **FR-04:** Calculate the final total after discount and tax, along with each person's share.
- **FR-05:** Print a formatted bill summary displaying all details and amounts.

## 3. Non-Functional Requirements
- **NFR-01 (Input Validation):** Reject negative numbers, non-numeric text where numbers are expected, or fewer than 1 person, and re-prompt the user without crashing.
- **NFR-02 (Financial Precision):** Display all monetary amounts rounded to 2 decimal places (e.g., `45.50`).
- **NFR-03 (Usability):** Keep prompts and output formatting clean, readable, and easy to follow.

## 4. Edge Cases
- Entering text such as `"abc"` instead of a numeric bill amount.
- Entering `0` for the number of people (preventing `ZeroDivisionError`).
- Entering a discount percentage greater than `100%`.
- In **Mode B**: Handling a mismatch if the sum of individual orders does not equal the total bill.

## 5. Out of Scope
- No Graphical User Interface (GUI) or database in this version.
- No automatic online currency conversion.

## 6. Business Rules
- **BR-01 (Tax & Discount Calculation Order):** Both tax and discount are calculated independently on the original base bill amount.
  - `tax_amount = base_bill * (tax_rate / 100)`
  - `discount_amount = base_bill * (discount_rate / 100)`
  - `final_total = base_bill + tax_amount - discount_amount`
- **BR-02 (Tax & Discount Distribution in Mode B):** In itemized split mode, the user chooses how tax and discount are distributed:
  - **Proportional:** Each person's share of tax and discount is proportional to their own order amount.
  - **Equal:** The total tax and total discount are divided equally across all people regardless of order size.
- **BR-03 (Total Validation in Mode B):** The user enters the base bill total first. After entering individual orders, the sum of all orders must match the base bill (within a `0.01` rounding tolerance); otherwise, the program displays the difference and prompts the user to re-enter the orders.