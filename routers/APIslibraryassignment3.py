
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Wings of Fire",
        "author": "A. P. J. Abdul Kalam",
        "available": True
    },
    {
        "id": 2,
        "title": "Godan",
        "author": "Munshi Premchand",
        "available": False
    },
    {
        "id": 3,
        "title": "Malgudi Days",
        "author": "R. K. Narayan",
        "available": True
    }
]


class BookCreate(BaseModel):
    title: str
    author: str
    available: bool = True


@app.get("/books")
def get_books(available: bool | None = None):
    if available is None:
        return books

    return [
        book for book in books
        if book["available"] == available
    ]


@app.get("/books/stats")
def get_book_stats():
    total = len(books)
    available_count = sum(
        1 for book in books if book["available"]
    )

    return {
        "total": total,
        "available": available_count
    }


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


@app.post("/books")
def create_book(book: BookCreate):
    for existing_book in books:
        if existing_book["title"].lower() == book.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Book title already exists"
            )

    new_book = {
        "id": max(b["id"] for b in books) + 1,
        "title": book.title,
        "author": book.author,
        "available": book.available
    }

    books.append(new_book)

    return new_book
