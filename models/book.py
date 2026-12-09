import random
from db import connection
from models.user import generate_user
import pymysql

GENRES = ["Mystery", "Adventure", "Fantasy"]
ADJECTIVES = ["Dark", "Forbidden", "Mysterious", "Hidden"]
NOUNS = ["Secret", "Kingdom", "Journey", "Love", "Shadow"]


def generate_book(author_id, author_name):
    genre = random.choice(GENRES)
    adjective = random.choice(ADJECTIVES)
    noun = random.choice(NOUNS)
    book_name = f"{adjective} {noun}: A {genre} story by {author_name}"

    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO books (name, category, author) VALUES (%s, %s, %s)",
            (book_name, genre, author_id),
        )
        book_id = cursor.lastrowid

    connection.commit()
    print(f"Book added: {book_name}")
    return book_id


def insert_book():
    user_id, user_name = generate_user()
    return generate_book(user_id, user_name)


def show_all_books():
    with connection.cursor(pymysql.cursors.DictCursor) as cursor:
        cursor.execute("SELECT * FROM books")
        books = cursor.fetchall()

    if not books:
        print("No books yet.")
        return

    for book in books:
        print(book["name"])

def show_book_by_id():
    while True:
        book_id = input("Enter book id: ")
        try:
            book_id = int(book_id)
            with connection.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM books WHERE id = %s", (book_id))
                book = cursor.fetchone()
                if not book:
                    print("Book not found")
                else:
                    print(book["name"])

        except ValueError:
            print("Invalid book id")
            continue


def delete_book_by_id():
    book_id = None
    while book_id is None:
        book_id = input("Enter book id: ")
        if book_id.isdigit():
            book_id = int(book_id)
            with connection.cursor(pymysql.cursors.DictCursor) as cursor:
                book = cursor.execute("DELETE FROM books WHERE id = %s", book_id)
                connection.commit()
                if not book:
                    print("Invalid book id, try again")
                    book_id = None
                else:
                    print(f"Book deleted")
        else:
            book_id = None
