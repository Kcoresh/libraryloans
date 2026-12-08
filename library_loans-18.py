# === Stage 18: Избранное ===
# Project: LibraryLoans
class Book:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = "available"
        self.is_favorite = False

    def is_favorite(self):
        return self.is_favorite

    def set_favorite(self, value):
        self.is_favorite = bool(value)

    def get_favorites(self):
        return [book for book in Book.all_books if book.is_favorite]

    def add_book(self):
        Book.all_books.append(self)

    def remove_book(self):
        Book.all_books.remove(self)


Book.all_books = []


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        self.books[book.title] = book

    def get_favorites(self):
        return [book for book in self.books.values() if book.is_favorite]

    def toggle_favorite(self, book, value):
        if book.title in self.books:
            self.books[book.title].set_favorite(value)

    def list_favorites(self):
        favorites = self.get_favorites()
        if not favorites:
            print("Избранных книг пока нет.")
            return
        print("Избранные книги:")
        for book in favorites:
            print(f"  - {book.title} ({book.author})")


if __name__ == "__main__":
    library = Library()

    book1 = Book("1984", "Джордж Оруэлл", "антиутопия")
    book2 = Book("Преступление и наказание", "Достоевский", "роман")
    book3 = Book("Мастер и Маргарита", "Булгаков", "фантастика")

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    library.toggle_favorite(book1, True)
    library.toggle_favorite(book2, True)
    library.toggle_favorite(book3, False)

    library.list_favorites()

    library.toggle_favorite(book1, False)
    library.list_favorites()
