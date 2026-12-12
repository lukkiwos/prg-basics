import re

file_name = "files.txt"
pattern = r"\.[A-Za-z0-9]{4}$"

try:
    with open(file_name, 'r', encoding="utf-8") as file:
        for line in file:
            name = line.strip()
            if re.search(pattern, name):
                print(name)

except FileNotFoundError:
    print("cd 08-FileHandling/Inne")