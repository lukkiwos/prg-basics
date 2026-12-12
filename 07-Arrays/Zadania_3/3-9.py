array = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]

longest_name = ""
for x in array:
    if len(x) > len(longest_name):
        longest_name = x

print("Names: ", end=" ")
for y in array:
    print(y, end=" ")

print(f"\nLongest name: {longest_name}")
