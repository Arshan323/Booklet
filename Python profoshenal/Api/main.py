from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def main_page():
    return {"message": "Hello World"}
# uvicorn main:app --reload
# forward
#overite
