categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

number = 0
highest_number = 0
category = ""

for item in range(len(categories)):
    if expenses[number] > highest_number:
        highest_number = expenses[number]
        category = categories[number]
    number += 1

print(f"The most expensive category is: {category} --- {highest_number}")
