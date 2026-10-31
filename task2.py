catalog = [
    {"title": "Мастер и Маргарита", "author": "Булгаков",
     "year": 1967, "genre": "роман", "on_loan": True},
    {"title": "Евгений Онегин", "author": "Пушкин",
     "year": 1833, "genre": "роман", "on_loan": False},
    {"title": "Стихотворения", "author": "Есенин",
     "year": 1926, "genre": "поэзия", "on_loan": False},
    {"title": "Вишнёвый сад", "author": "Чехов",
     "year": 1904, "genre": "пьеса", "on_loan": True},
    {"title": "Руслан и Людмила", "author": "Пушкин",
     "year": 1820, "genre": "поэма", "on_loan": False},
    {"title": "Три сестры", "author": "Чехов",
     "year": 1901, "genre": "пьеса", "on_loan": False},
]


def find_by_author(catalog, author):
    titles = [book["title"] for book in catalog if book["author"] == author]
    return titles if titles else "пусто."


def available_titles(catalog):
    books = [book["title"] for book in catalog if not book["on_loan"]]
    return books if books else "нет доступых книг."


def books_grouped_by_genre(catalog):
    result = {}
    for book in catalog:
        genre = book["genre"]
        if genre not in result:
            result[genre] = []
        if not book["on_loan"]:
            result[genre].append(book["title"])
    return result


print("Книги Пушкина:", find_by_author(catalog, "Пушкин"))
print("Книги Чехова:", find_by_author(catalog, "Чехов"))
print("Книги Толстого:", find_by_author(catalog, "Толстой"))

print("Доступные книги:", available_titles(catalog))

print("Жанры:", books_grouped_by_genre(catalog))