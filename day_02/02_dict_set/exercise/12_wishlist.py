# TODO: Fill in the details of the item you plan to buy
order = {
    "Name":   "Smartphone" ,
    "Info":   "Latest model smartphone" ,
    "Price":  70000.0 ,
    "Stock":  25 ,
}
# TODO: Print the item details in the following format:
"""
Order:
	Name: item name
	Info: item info
	...
"""
print("Order:")
for Name, Info in order.items():
    print(Name, Info)