computer_store = {
    'Laptop': 15,
    'Desktop PC': 10,
    'Monitor': 25,
    'Keyboard': 50,
    'Mouse': 60,
    'External Hard Drive': 30,
    'Printer': 12,
    'Router': 20,
    'USB Flash Drive': 100,
    'Graphics Card': 8
}

count = 0

for key, value in computer_store.items():
    print(f"{key} : {value}")
    count += value

print()
print(f"Total number of products in the store: {count}")