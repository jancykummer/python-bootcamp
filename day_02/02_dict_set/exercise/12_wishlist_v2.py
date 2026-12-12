def print_order(order):

# TODO: Fill in the details of the items you plan to buy
order = {
    "Name":   "Smartphone" ,
    "Info":   "Latest model smartphone" ,
    "Price":  70000.0 ,
    "Stock":  25 ,
}
# TODO: Print the item details in the following format (for each item):
"""
Order:
	Name: item name
	Info: item info
	...
"""
print("Order:")
for Name, Info in order.items():
    print(Name, Info)
def print_order(order):
    print("Order:")
    for key, value in order.items():
        print(f"\t{key}: {value}")

def print_orders(orders):
    for order in orders:
        print_order(order)


print_orders(wishlist)