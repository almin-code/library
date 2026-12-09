from db import connection
from models.book import insert_book, show_all_books, show_book_by_id, delete_book_by_id

MENU = (
    "\nChoose an option:\n"
    "1. Create new random book\n"
    "2. Show all books\n"
    "3. Show book by id\n"
    "4. Delete book by id\n"
    "0. Exit\n"
    ": "
)

try:
    while True:
        choice = input(MENU).strip()

        if choice == "1":
            insert_book()
        elif choice == "2":
            show_all_books()
        elif choice == "3":
            show_book_by_id()
        elif choice == "4":
            delete_book_by_id()
        elif choice == "0":
            break
        else:
            print("Invalid choice, try again.")
finally:
    connection.close()