class Book:
    def __init__(self,title,author,genre,id = None):

        self.title = title
        self.author = author
        self.genre = genre
        self.id = id
    def __repr__(self):
        return f"Book(id={self.id}, title={self.title}), author={self.author}, genre={self.genre}"

class library:
    index = 1
    def __init__(self):
        self.books = []
    def add_book(self,title,author,genre):
        book = Book(title,author,genre,id)
        self.books.append(book)
        book.id = library.index
        library.index += 1
        print(f"Added {book}")
    def show_all_books(self):
        if not self.books:
            return "No books yet"
        else:
            print("All books")
            for book in self.books:
                return self.books
        return self.books
    def find_book(self,id):
        if not self.books:
            return "there is no book with that id"
        for book in self.books:
            if book.id == id:
                return book

my_library = library()
my_library.add_book("python",author="Arshan",genre="learn")
my_library.add_book("java",author="Arshan",genre="learn")
my_library.add_book("js",author="Arshan",genre="learn")
# print(my_library.show_all_books())
# print() فقط در ترمینال
print("------------------------------------")
print(my_library.find_book(2))

