from fastapi import FastAPI
from library import library
my_library = library()

my_library.add_book("python",author="Arshan",genre="learn")
my_library.add_book("java",author="Arshan",genre="learn")
my_library.add_book("js",author="Arshan",genre="learn")
app = FastAPI()
@app.get("/")
def read_main():
    return "Be ketup-khone ma khosh amadid :D"
#uvicorn main:app --reload
@app.get("/books")
def read_books():
    return my_library.show_all_books()
# local host in your own computer in your crome local host address
@app.get(path="/books/id/{book_id}")
def find_book_by_id(book_id:str): # important half
    if not isinstance(book_id, int):
        return "id must be an integer"
    return my_library.find_book(id)
# str == int == float in crome
# uvicorn main2:app --reload