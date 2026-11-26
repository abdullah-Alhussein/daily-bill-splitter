def calculate_bill_summary(base_bill, tax_rate, discount_rate):
    tax_amount = base_bill * (tax_rate / 100)
    discount_amount = base_bill * (discount_rate / 100)
    final_total = base_bill + tax_amount - discount_amount
    return {
        "base_bill": base_bill,
        "tax_amount": tax_amount,
        "discount_amount": discount_amount,
        "final_total": final_total
    }


def calculate_equal_split(final_total,num_people):
    if num_people <= 0:
        raise ValueError("Number of people must be at least 1.")
    return final_total / num_people


def calculate_itemized_split(
    orders: list,
    tax_rate: float,
    discount_rate: float,
    distribution_mode: str,
) -> list:
    if not orders:
        return []

    if distribution_mode not in ("proportional", "equal"):
        raise ValueError("Distribution mode must be 'proportional' or 'equal'.")

    shares = []

    if distribution_mode == "equal":
        base_bill = sum(person["order"] for person in orders)
        tax_amount = base_bill * (tax_rate / 100)
        discount_amount = base_bill * (discount_rate / 100)
        tax_per_person = tax_amount / len(orders)
        discount_per_person = discount_amount / len(orders)

    for person in orders:
        name = person["name"]
        order = person["order"]

        if distribution_mode == "equal":
            final_share = order + tax_per_person - discount_per_person
        else:
            tax = order * (tax_rate / 100)
            discount = order * (discount_rate / 100)
            final_share = order + tax - discount

        shares.append({
            "name": name,
            "order": order,
            "final_share": final_share,
        })

    return shares
