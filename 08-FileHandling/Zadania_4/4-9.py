import csv


print("GRAPHIC DESIGNERS")
print("=================")

with open("it_company.csv", 'r', encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    n = 1
    for row in reader:
        if row["Job Title"] == "Graphic Designer":
            print(f"{n}. {row["First Name"]} {row["Last Name"]}, {row["Email"]}")
            n += 1