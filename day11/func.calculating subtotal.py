def calculate_subtotal(items, prices):
    if len(items) != len(prices):
        raise ValueError("Item and price lists must have the same length")


    subtotal = 0
    for i in range(len(items)):
        subtotal += prices[i]
    return subtotal

def apply_discount(subtotal, discount_rate):


    if discount_rate < 0 or discount_rate > 1:
        raise ValueError("Discount rate must be between 0 and 1")
    return subtotal * (1 - discount_rate)


def calculate_total(subtotal, tax_rate):

    if tax_rate < 0 or tax_rate > 1:
        raise ValueError("Tax rate must be between 0 and 1")
    return subtotal * (1 + tax_rate)

def print_receipt(items, prices, subtotal, discount, total):


    print("-" * 30)
    print("Grocery Recepit")
    print("-" * 30)
    for i in range(len(items)):
        print(f"{items[i]}: ₹{prices[i]:.2f}")
    print("-" * 30)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: ${discount:.2f}")
    print("-" * 30)
    print(f"Total: ${total:.2f}")
    print("-" * 30)

item_names = ["Milk", "Bread", "Eggs", "Apples"]
item_prices = [3.99, 14.99, 50.24, 99.22]
discount_percentage = 0.5
sales_tax= 0.5
subtotal = calculate_subtotal(item_names, item_prices)
discount_amount = subtotal * discount_percentage
total_cost = calculate_total(apply_discount(subtotal, discount_percentage), sales_tax)

print_receipt(item_names, item_prices, subtotal, discount_amount, total_cost)

