def get_valid_float(prompt,min_value,max_value=None):
    while True:
        try:
            value=float(input(prompt))
            if value < min_value:
                print(f"Value must be greater than or equal to {min_value}. Please try again.")
                continue
            if max_value is not None and value>max_value:
                print(f"Value must be less than or equal to {max_value}. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_valid_int(prompt,min_value):
    while True:
        try:
            value=int(input(prompt))
            if value < min_value:
                print(f"Value must be greater than or equal to {min_value}. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_valid_choice(prompt, valid_choices):
    normalized_choices = [choice.lower() for choice in valid_choices]
    while True:
        user_choice = input(prompt).strip().lower()
        if user_choice in normalized_choices:
            return user_choice
        else:
            print(f"Invalid choice. Please choose from {', '.join(valid_choices)}.")



def get_itemized_orders(base_bill,num_people):
    while True:
        orders=[]
        for i in range(1,num_people+1):
            while True:
                name=input(f"Enter the name of person {i}: ").strip()
                if not name:
                    print("Name cannot be empty. Please try again.")
                    continue
                break
            order = get_valid_float(f"Enter {name}'s order amount: ", 0)
            orders.append({"name": name, "order": order})
        total_orders = sum(person["order"] for person in orders)
        if abs(total_orders - base_bill) <= 0.01:
            return orders
        else:
            print(f"Total orders ({total_orders:.2f}) do not match the base bill ({base_bill:.2f}). Please re-enter.")
