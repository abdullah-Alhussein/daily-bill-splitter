# System Design — Daily Bill Splitter

## 1. Module Architecture
The project separates input handling, calculations, and output formatting into distinct modules inside `src/`, with `main.py` acting as the central coordinator (loose coupling):

- `src/main.py`: Orchestrates the program flow by calling `input_handler` to collect data, passing it to `calculator`, and sending the final results to `display`.
- `src/input_handler.py`: Prompts the user for all required inputs (bill amount, tax, discount, split mode, and individual orders), validates them, and returns clean data to `main.py`.
- `src/calculator.py`: Performs pure financial calculations (tax, discount, final total, and equal or itemized splits) and returns the results without any input or print statements.
- `src/display.py`: Formats and prints the final bill summary and each person's share clearly to the console.

---

## 2. Function Signatures

### `src/calculator.py`
- `calculate_bill_summary(base_bill: float, tax_rate: float, discount_rate: float) -> dict`: Calculates tax amount, discount amount, and final total based on `BR-01`.
- `calculate_equal_split(final_total: float, num_people: int) -> float`: Splits the final total equally among the given number of people (Mode A).
- `calculate_itemized_split(orders: list, tax_rate: float, discount_rate: float, distribution_mode: str) -> list`: Calculates each person's final share based on their order and the chosen tax/discount distribution mode (`proportional` or `equal`, per `BR-02`).

### `src/input_handler.py`
- `get_valid_float(prompt: str, min_value: float, max_value: float = None) -> float`: Prompts the user for a float within the allowed range, re-prompting on invalid input (handles `NFR-01`).
- `get_valid_int(prompt: str, min_value: int) -> int`: Prompts the user for an integer greater than or equal to `min_value` (e.g., at least `1` person to prevent `ZeroDivisionError`).
- `get_valid_choice(prompt: str, valid_choices: list) -> str`: Prompts the user to pick an option from `valid_choices` (such as split mode `A`/`B` or distribution mode `proportional`/`equal`) and rejects invalid inputs.
- `get_itemized_orders(base_bill: float, num_people: int) -> list`: Collects each person's name and order amount in Mode B, validates that the total matches `base_bill` within a `0.01` tolerance (`BR-03`), and re-prompts on mismatch.

### `src/display.py`
- `display_bill_summary(summary: dict) -> None`: Prints the base bill, discount amount, tax amount, and final total rounded to 2 decimal places (`NFR-02`).
- `display_equal_split(share_per_person: float, num_people: int) -> None`: Prints the number of people and the equal share per person (Mode A).
- `display_itemized_split(shares: list) -> None`: Prints a formatted breakdown of each person's name and final share (Mode B).

### `src/main.py`
- `main() -> None`: Entry point that coordinates calling input, calculation, and display functions in sequence.

---

## 3. Data Structures

### 1. Bill Summary (`summary: dict`)
Returned by `calculate_bill_summary()` and passed to `display_bill_summary()`:
```python
{
    "base_bill": 200.0,
    "discount_amount": 20.0,
    "tax_amount": 30.0,
    "final_total": 210.0
}
```

### 2. Individual Orders (`orders: list[dict]`)
Returned by `get_itemized_orders()` in Mode B. Using a list of dictionaries prevents overwriting entries when two people share the same name:
```python
[
    {"name": "Ahmed", "order": 120.0},
    {"name": "Ahmed", "order": 80.0}
]
```

### 3. Final Itemized Shares (`shares: list[dict]`)
Returned by `calculate_itemized_split()` and passed to `display_itemized_split()`:
```python
[
    {"name": "Ahmed", "order": 120.0, "final_share": 126.0},
    {"name": "Ahmed", "order": 80.0, "final_share": 84.0}
]
```

---

## 4. Program Flow

The execution inside `main()` follows these steps in order:

1. **Collect Base Bill Inputs:**
   - Call `get_valid_float()` to read `base_bill` (`>= 0`), `discount_rate` (`0` to `100`), and `tax_rate` (`>= 0`).
2. **Calculate Summary (`BR-01`):**
   - Call `calculate_bill_summary(base_bill, tax_rate, discount_rate)` to compute `summary`.
3. **Select Mode & Headcount:**
   - Call `get_valid_choice()` to ask for split mode (`"A"` for Equal, `"B"` for Itemized).
   - Call `get_valid_int()` to read `num_people` (`>= 1`).
4. **Execute Chosen Split Mode:**
   - **If Mode A (Equal Split):**
     1. Call `calculate_equal_split(summary["final_total"], num_people)` to get `share_per_person`.
     2. Call `display_bill_summary(summary)` then `display_equal_split(share_per_person, num_people)`.
   - **If Mode B (Itemized Split):**
     1. Call `get_itemized_orders(base_bill, num_people)` (loops until the sum of orders matches `base_bill` within `0.01`, per `BR-03`).
     2. Call `get_valid_choice()` to choose tax/discount distribution (`"proportional"` or `"equal"`, per `BR-02`).
     3. Call `calculate_itemized_split(orders, tax_rate, discount_rate, distribution_mode)` to get `shares`.
     4. Call `display_bill_summary(summary)` then `display_itemized_split(shares)`.