print(" Welcome to the Profit & Loss Calculator ")

item = input("Enter the item name: ")
cost_price = int(input("Enter the Cost Price (CP): "))
selling_price = int(input("Enter the Selling Price (SP): "))

print("\n Calculating result...\n")

if selling_price > cost_price:
    profit = selling_price - cost_price
    print("Result: PROFIT 🎉")
    print("Item:", item)
    print("Profit Amount:", profit)
elif selling_price < cost_price:
    loss = cost_price - selling_price
    print("Result: LOSS 😟")
    print("Item:", item)
    print("Loss Amount:", loss)
else:
    print("Result: NO PROFIT, NO LOSS")
    print("Item:", item)

print("\nThank you for using the calculator!")
