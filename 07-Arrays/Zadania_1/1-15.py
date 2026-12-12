###
# Bubble sort
#

def bubble_sort(arr):
    x = 0
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                x = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = x
    return arr

car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
print(f"Car fuel consumption before sorting: {car_fuel_consumption}")

sorted_car_fuel_consumption = bubble_sort(car_fuel_consumption) 
print(f"Car fuel consumption after sorting: {sorted_car_fuel_consumption}\n")


bank_transactions = [-150, -20, 300, -45, -60, 500, -120]
print(f"Bank transactions before sorting: {bank_transactions}")

sorted_bank_transactions = bubble_sort(bank_transactions)
print(f"Bank transactions after sorting: {sorted_bank_transactions}")
