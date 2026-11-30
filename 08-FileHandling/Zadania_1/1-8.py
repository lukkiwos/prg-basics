def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

file_content = read_from_file('pets.txt')
file_split = file_content.split()

count = 0
for line in file_split:
    count += len(line)

print(f"Total words in the text: {count}")
