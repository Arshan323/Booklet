from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def main_page():
    return {"message": "Hello World"}
# uvicorn main:app --reload
# cd Desktop
# c:\
# files//C://
# cd .
# .venv\Scripts\activate
@app.get(path="/get_name")
def get_name():
    return {"my name":"arshan"}
# ctrl + c
# play: int  = 10
@app.get("/calculator/{first}/{second}")
def calculator(first: int, second: int):
    return first + second

@app.get("/signup")
def sign(name, email):
    return {"name": name, "email": email}
# pip freeze > requirement.txt
# python -m venv .venv