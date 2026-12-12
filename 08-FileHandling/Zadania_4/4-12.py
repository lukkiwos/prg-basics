import csv

def read_books(file_name):
    with open(file_name, 'r', encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def filter_books(books, genre):
    result = []
    for book in books:
        if book["Genre"] == genre:
            result.append(book)
    return result


def save_books(books, output_file):
    with open(output_file, 'w', encoding="utf-8") as file:
        for book in books:
            line = f"{book["Title"]}, {book["Author"]}, {book["Genre"]}, {book["Year"]}"
            file.write(line)


genre_files = {
    "Fantasy": "books_fantasy.txt",
    "Historical": "books_historical.txt",
    "Romance": "books_romance.txt",
    "Classic": "books_classic.txt",
}


try:
    all_books = read_books("books.csv")

    for genre, output_file in genre_files.items():
        filtered = filter_books(all_books, genre)
        save_books(filtered, output_file)

    print("Gotowe — pliki zostały utworzone.")
except FileNotFoundError:
    print("Nie znaleziono pliku books.csv")

# cd 08-FileHandling/Inne