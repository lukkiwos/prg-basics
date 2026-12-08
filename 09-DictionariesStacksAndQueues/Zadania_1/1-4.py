person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}

# 1. Display name
print(f"1. {person['name']}\n")

# 2. Display hobby
print(f"2. {person['hobby']}\n")

# 3. Display the entire contents of the dictionary
print(f"3. {person}\n")

# 4. Change surname to 'Nowak'
person['surname'] = 'Nowak'

# 5. Change person's marriage status
person['married'] = False

# 6. Add gender: 'male'
person['gender'] = 'male'

# 7. Add a new hobby: 'bicycle'
person['hobby'].append('bicycle')

# 8. Add work phone to existing phones: '313131444'
person['phone'].update({"work":"313131444"})

# 9. Display the entire contents of the dictionary (iterate over dictionary items)
print("9. ")
for key, value in person.items():
    print(f"{key} : {value}")
