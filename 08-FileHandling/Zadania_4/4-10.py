import csv

file_name = "clothing.csv"

try:
    with open(file_name, 'r', encoding="utf-8", newline="") as file:
        content = csv.DictReader(file)
        for row in content:
            if float(row["Price"]) < 60 and float(row["Stock_Quantity"]) < 40:
                print(f"{row["Product_ID"]}. {row["Product_Name"]}, {row["Category"]}, {row["Size"]}, {row["Color"]}")

except FileNotFoundError:
    print("cd 08-FileHandling/Inne")