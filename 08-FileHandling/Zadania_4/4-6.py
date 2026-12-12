file_name = input("File name: ") #pets.txt

try:
    with open(file_name, 'r', encoding="utf-8") as file:
        lines = 0
        characters = 0
        words = 0

        for x in file:
            lines += 1
            characters += len(x)
            words += len(x.split())



    print(f"Number of lines: {lines}")
    print(f"Number of characters: {characters}")
    print(f"Number of words: {words}")


except FileNotFoundError:
    print("cd 08-FileHandling/Inne")