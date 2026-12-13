price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

total = 0
for key, value in price_list.items():
    print(f"{key} : {value}")
    total += value
print(f"\nTotal value of the products before discount: {total:.2f}\n")


print(f"List of products and their prices after the 10% discount: ")
total_after = 0
for key, value in price_list.items():
    value *= 0.9
    print(f"{key} : {value:.2f}")
    total_after += value

print(f"\nTotal value of the products after discount: {total_after:.2f}")
