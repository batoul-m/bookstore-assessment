# Bookstore Project

This is a small command‑line **Bookstore management** app written in Python that uses **MySQL** to store books.  
You can:

- **Import books from a file** (`inventory.txt`)
- **Add a book manually** from the terminal
- **List all books** currently stored
- **Count the total number of books** in the inventory

The main entry point is `book_store_app.py`, which presents a simple text menu.

---

## Project Structure

- **`book_store_app.py`**: CLI entry point; shows the menu and routes user choices to operations.
- **`core/book.py`**: `Book` model (title and price) with a friendly string representation and price comparison.
- **`core/db_connection.py`**: `DatabaseConnection` singleton that:
  - Connects to MySQL using `mysql-connector-python`
  - Ensures the database (`bookstore_db`) exists
  - Ensures the `books` table exists
  - Supports context‑manager usage (`with DatabaseConnection() as conn:`)
- **`core/decorators.py`**: `@audit_log` decorator that logs function calls, success, and errors.
- **`core/generators.py`**: `book_line_generator` that yields non‑empty lines from a text file (used to import books).
- **`core/operations.py`**:
  - `_insert_book(book)` – inserts a `Book` into the `books` table.
  - `import_from_file(filename)` – reads lines like `"Title, 9.99"` from a file and inserts them.
  - `add_book_manually()` – interactive prompt to add a single book.
  - `fetch_books()` – returns all books from the database as `Book` objects.
  - `count_total_inventory()` – returns the total number of rows in `books`.
- **`inventory.txt`**: Sample inventory file used when importing from file.
- **`requirements.txt`**: Python dependencies (currently `mysql-connector-python`).

---

## Requirements

- **Python**: 3.12 (matches the included `venv`), or a compatible 3.x version.
- **MySQL Server** running locally.
- A MySQL user with:
  - **host**: `localhost`
  - **user**: `root`
  - **password**: `123456`

> These defaults are hard‑coded in `core/db_connection.py`.  
> If your environment is different, you should edit that file or override via code.

---

## Setup Instructions

1. **Create and activate a virtual environment** (recommended):

   ```bash
   cd " /home/user/Desktop/vsCode/Harri training/book store"
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure MySQL is running** and that the configured user can:
   - Connect to `localhost`
   - Create databases
   - Create tables

   On first run, the app will:
   - Create the `bookstore_db` database if it does not exist.
   - Create the `books` table if it does not exist.

---

## Running the Application

From the project root (with the virtual environment activated):

```bash
python book_store_app.py
```

You will see a menu like:

```text
=== BOOKSTORE SYS ===
1. Import Books from File
2. Add Book Manually
3. Show All Books
4. Count Inventory
5. Exit
```

- **Option 1 – Import Books from File**
  - When prompted for the file name, you can press Enter to use the default `inventory.txt`.
  - Each line in the file should be of the form:  
    `Book Title, 19.99`

- **Option 2 – Add Book Manually**
  - You will be prompted for a title and price.
  - Input is validated so that price must be a valid number.

- **Option 3 – Show All Books**
  - Displays all books from the `books` table in the format:  
    `Title - $price`

- **Option 4 – Count Inventory**
  - Prints the total number of books currently stored in the database.

- **Option 5 – Exit**
  - Closes the application.

---

## Modifying Database Settings

Database settings are defined in `core/db_connection.py` in the `DatabaseConnection` class constructor:

- **`host`** (default: `"localhost"`)
- **`user`** (default: `"root"`)
- **`password`** (default: `"123456"`)
- **`database_name`** (default: `"bookstore_db"`)

To use a different user, password, or database:

- You can either **edit these defaults** in `DatabaseConnection.__init__`, or
- Instantiate `DatabaseConnection(host=..., user=..., password=..., database_name=...)` once at startup in `book_store_app.py`.

---

## Example Inventory File Format

`inventory.txt` should have one book per line, in the format:

```text
Clean Code, 29.99
The Pragmatic Programmer, 25.50
Refactoring, 32.00
```

Blank lines are ignored. Lines that do not contain a `title, price` pair are logged as warnings and skipped.

---

## Notes & Limitations

- This is a **simple assessment / training project**, not a production system.
- No authentication, authorization, or multi‑user support is implemented.
- There is **no advanced validation** beyond basic checks (e.g., price must be numeric).
- All records go into a single `books` table with just `title` and `price`.

You can extend this project by adding:

- Additional fields (author, ISBN, stock, categories, etc.)
- Update/delete operations
- Reporting features (e.g., filter by price, sort by title)
- A web UI or REST API layer.


