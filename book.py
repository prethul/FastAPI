from fastapi import FastAPI,Path,HTTPException,Query, Body
import json

app = FastAPI()

def load_books_data():
    with open('books.json','r') as data:
        data = json.load(data)
    return data    
        

@app.get("/")
def home():
    return "Book Library API"

@app.get("/books")
def books():
    data = load_books_data()
    return data


@app.get("/books/{book_id}")
def view_books(book_id :str = Path(...,description = "Books id of books",example = 1)):
    data = load_books_data()
    
    if book_id in data:
        return data[book_id]
    else:
        raise HTTPException(status_code = 404, detail = "books not found")