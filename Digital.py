import asyncio
from typing import Dict, List

# Sample database
books: List[Dict] = [
    {"id": 1, "title": "Python Basics", "available": True},
    {"id": 2, "title": "Web Development", "available": True},
]

# Users database
users: Dict[int, str] = {
    101: "Diza Kesuma Kussy",
    102: "John Kamara",
}

borrowed_books: Dict[int, int] = {}  # user_id -> book_id


# Simulate borrowing a book
async def borrow_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(1)  # simulate delay

    user_name = users.get(user_id, "Unknown User")

    for book in books:
        if book["id"] == book_id and book["available"]:
            book["available"] = False
            borrowed_books[user_id] = book_id
            return f"{user_name} borrowed '{book['title']}'"

    return f"{user_name} tried to borrow book {book_id}, but it is not available"


# Simulate returning a book
async def return_book(user_id: int) -> str:
    await asyncio.sleep(1)

    user_name = users.get(user_id, "Unknown User")

    if user_id in borrowed_books:
        book_id = borrowed_books[user_id]

        for book in books:
            if book["id"] == book_id:
                book["available"] = True
                title = book["title"]

        del borrowed_books[user_id]
        return f"{user_name} returned '{title}'"

    return f"{user_name} has no borrowed book"


# Simulate multiple users
async def main():
    tasks = [
        borrow_book(101, 1),
        borrow_book(102, 1),  # conflict case
        return_book(101),
    ]

    results = await asyncio.gather(*tasks)

    for result in results:
        print(result)


# Run program
asyncio.run(main())