from core.operations import (
    import_from_file,
    add_book_manually,
    fetch_books,
    count_total_inventory
)
from core.db_connection import DatabaseConnection


MENU = """
=== 📚 BOOKSTORE SYS ===
1. Import Books from File
2. Add Book Manually
3. Show All Books
4. Count Inventory
5. Exit
"""


def main():
    # initialize singleton DB (creates DB + table)
    DatabaseConnection()

    while True:
        print(MENU)
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            filename = input("File name (default inventory.txt): ").strip()
            if not filename:
                filename = "inventory.txt"
            import_from_file(filename)

        elif choice == "2":
            add_book_manually()

        elif choice == "3":
            books = fetch_books()
            print("\n=== ALL BOOKS ===")
            if not books:
                print("No books found.")
            else:
                for i, b in enumerate(books, 1):
                    print(f"{i}. {b}")
            print("=================\n")

        elif choice == "4":
            total = count_total_inventory()
            print(f"[INFO] Total books: {total}")

        elif choice == "5":
            print("Goodbye ")
            break

        else:
            print("[WARN] Invalid choice.")


if __name__ == "__main__":
    main()
