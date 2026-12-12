def occurs(number, array):
    if number in array:
        return True
    else:
        return False

if __name__ == "__main__":
    number1 = int(input("Number: "))
    array1 = [15, 38, 7, 23, 14]
    print("Array: ", end="")
    for x in array1:
        print(x, end=" ")
    print()
    if occurs(number1, array1):
        print(f"Result: Number {number1} appears in the array")
    elif not occurs(number1, array1):
        print(f"Result: Number {number1} does not appear in the array")
