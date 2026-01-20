from core.db_connection import DatabaseConnection
from core.book import Book
from core.decorators import audit_log
from core.generators import book_line_generator


def _insert_book(book: Book):
    with DatabaseConnection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO books (title, price) VALUES (%s, %s)",
            (book.title, book.price)
        )
        cursor.close()


@audit_log
def import_from_file(filename: str):
    count = 0
    for line in book_line_generator(filename):
        try:
            title_part, price_part = line.split(",", 1)
            title = title_part.strip()
            price = float(price_part.strip())
        except ValueError:
            print(f"[WARN] Invalid line: {line}")
            continue

        book = Book(title, price)
        _insert_book(book)
        count += 1

    print(f"[INFO] Imported {count} books.")


@audit_log
def add_book_manually():
    title = input("Enter book title: ").strip()
    if not title:
        print("[WARN] Title cannot be empty.")
        return

    while True:
        price_input = input("Enter price: ").strip()
        try:
            price = float(price_input)
            break
        except ValueError:
            print("[WARN] Enter a valid number.")

    book = Book(title, price)
    _insert_book(book)
    print(f"[INFO] Book added: {book}")


@audit_log
def fetch_books():
    books = []
    with DatabaseConnection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT title, price FROM books")
        rows = cursor.fetchall()
        cursor.close()

    for title, price in rows:
        books.append(Book(title, price))
    return books


@audit_log
def count_total_inventory():
    with DatabaseConnection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM books")
        (count,) = cursor.fetchone()
        cursor.close()
    return count
