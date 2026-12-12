with open("numbers.txt", 'w', encoding="utf-8") as file:
    for x in range(1, 101):
        line = f"{x}, {x**2}, {x**3}"
        print(line)
        file.write(line + "\n")