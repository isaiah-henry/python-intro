#Project: E-commerce checkout and order validation system
#You are a software engineer building the checkout logic for an online retailer. 
# Your program must calculate order costs,
#  determine discount eligibility and validate whether an order can be processed.

#inputs from user
customer_name = input("Name: ")
customer_age = int(input("Age: "))
product_name = input("Product name: ").title()
price_per_unit = float(input("Unit price: "))
quantitty_requested = int(input("Quantity requested: "))
available_stock = int(input("Available stock: "))
premium_membership = input("Premium member? ").lower()
account_balance = float(input("Account balance: "))
promotional_code = input("Promotional code ")

# discount eligibility 
# discount = 15%
qualifies_for_discount = customer_age >= 18 and (price_per_unit * quantitty_requested) >= 100 and ("yes" in premium_membership) or ("SAVE15" in promotional_code) and ("Clearance" and "Used" not in product_name)
discount_calculator_value = 0.85
discount_total =  price_per_unit * quantitty_requested * discount_calculator_value

# order calulations
total_before_discount = price_per_unit * quantitty_requested
monetary_discount = 0.15 * total_before_discount
value_after_discount = total_before_discount * 0.85
delivery_fee = 4.99
free_delivery = 00.00
remaining_account_balance = account_balance - value_after_discount
max_affordability = remaining_account_balance // price_per_unit


print("Order Summary")
print("")
print("Customer ", customer_name)
print("Product ", product_name)
print("Quantity ", quantitty_requested)
print("")
print("Original order value ", total_before_discount)
print("Discount eligibility", qualifies_for_discount)
print("Discount received ", monetary_discount)

if value_after_discount >= 75:
    print("Discounted order value ", value_after_discount)
else:
    print("Discounted order value ", value_after_discount + delivery_fee)

if value_after_discount >= 75:
    print("Delivery charge ", delivery_charge)
else:
    print("Delivery charge ", free_delivery)

print("Final order cost ", )

