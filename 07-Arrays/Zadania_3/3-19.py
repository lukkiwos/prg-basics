def count(number, values):
    occurences = values.count(number)
    return occurences


if __name__ == "__main__":
    values1 = (50,20,40,50,30,50)

    print("Tuple: ", end="")
    for x in values1:
        print(x, end=" ")

    number1 = int(input("\nValue: "))
    print(f"Number of occurrences: {count(number1, values1)}")
