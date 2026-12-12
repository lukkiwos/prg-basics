# Weekly expenses for different categories
# [Food, Transport, Utilities]

monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]


# Calculates expenses
# Use loop statements

food_expenses = 0
transport_expenses = 0
utilities_expenses = 0

for row in monthly_expenses:
    food_expenses += row[0]
    transport_expenses += row[1]
    utilities_expenses += row[2]


weeks = []
for row in monthly_expenses:
    week_sum = 0
    for element in row:
        week_sum += element
    weeks.append(week_sum)


total = 0
for row in monthly_expenses:
    for element in row:
        total += element

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print(f"Food: {food_expenses}")
print(f"Transport: {transport_expenses}")
print(f"Utilities: {utilities_expenses}")
print(f"Week 1: {weeks[0]}")
print(f"Week 2: {weeks[1]}")
print(f"Week 3: {weeks[2]}")
print(f"Week 4: {weeks[3]}")
print('---------------')
print(f"TOTAL: {total}")