def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

file_content = read_from_file('pets.txt')
file_split = file_content.split()

length = len(file_split)

print(f"Total words in the text: {length}")
