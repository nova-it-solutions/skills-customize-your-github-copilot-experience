# Starter Code: FastAPI Book API

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "The Lightning Thief",
        "author": "Rick Riordan",
        "year": 2005,
    }
]


class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    year: int = Field(gt=0)


@app.get("/")
def read_root():
    # Return a welcome message
    pass


@app.get("/health")
def health_check():
    # Return a health status
    pass


@app.get("/books")
def get_books():
    # Return all books
    pass


@app.get("/books/{book_id}")
def get_book(book_id: int):
    # Find and return the requested book
    # Return a 404 response when the book is not found
    pass


@app.post("/books", status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate):
    # Create a unique ID and add the book to the list
    pass


@app.put("/books/{book_id}")
def update_book(book_id: int, book: BookCreate):
    # Replace the matching book
    # Return a 404 response when the book is not found
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # Remove the matching book
    # Return a 404 response when the book is not found
    pass
