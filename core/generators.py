def book_line_generator(filename: str):
    try:
        with open(filename, encoding="utf-8") as f:
            for raw in f:
                line = raw.strip()
                if line:
                    yield line
    except FileNotFoundError:
        print(f"[ERROR] file not found: {filename}")