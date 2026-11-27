class LibraryItem:
    def __init__(self, id, title, year):
        self.id = id
        self.title = title
        self.year = year
        self.is_available = True


class Book(LibraryItem):
    def __init__(self, id, title, year, is_available, author, genre):
        super().__init__(id, title, year, is_available)
        self.autor = author
        self.genre = genre


class Magazine(LibraryItem):
    def __init__(self, id, title, year, is_available, issue_number):
        super().__init__(self, id, title, year, is_available)
        self.issue_number = issue_number


class Reader:
    def __init__(self, id, name, borrowed_items):
        self.id = id
        self.name = name
        self.borrowed_items = borrowed_items

class Library:
    def __init__(self, literature, Reader, given, returned):
        self.items = []
        self.literature = []
        self.Readers = []
        self.given = []
        self.returned = []

    def add_literature(self, item):
        self.literature.append(item)

    def get_info(self):
        if self.literature != []:
            print(f"literature - {self.literature}")

        else:
            print("No literature")

    def add_Reader(self, reader):
        self.Readers.append(reader)
    def get_info(self):
        if self.Readers != []:
                print(f"Reader - {self.name}")

        else:
                print("No Readers")

    def given(self, Book, Magazine):
        self.Book.is_available = False

    def get_info(self):
        if self.given != []:
                print(f"given - {self.name}")

        else:
            print("No given")


    def returned(self, Book, Magazine):
        self.Book.is_available = True

    def get_info(self):
        if self.returned != []:
                print(f"returned - {self.name}")

        else:
            print("No returned")


library = Library(LibraryItem, Reader, 'given', 'returned')

book = Book(1, "Кобзар", 1840,True, "Тарас Шевченко", "Поезія")
magazine = Magazine(2, "Наука", 2025, 5)
reader = Reader(1, "Андрій")

library.add_literature(book)
library.add_literature(magazine)
library.add_Reader(reader)

library.borrow_item(reader, book)
library.return_item(reader, book)
library.search_by_title("Кобзар")

print("\nІнтроспекція:")
print(type(book))
print(isinstance(book, LibraryItem))
print(hasattr(book, "author"))
print(dir(book))
print(dir(library))









