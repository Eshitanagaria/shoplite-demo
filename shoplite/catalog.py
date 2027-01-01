import sqlite3

PRODUCTS = [("Keyboard", 1499.0), ("Mouse", 599.0), ("Monitor", 8999.0),
            ("USB Cable", 199.0), ("Webcam", 2499.0), ("Headphones", 1999.0)]


def connect():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE products (name TEXT, price REAL)")
    db.executemany("INSERT INTO products VALUES (?, ?)", PRODUCTS)
    return db


def search(db, query):
    sql = f"SELECT name, price FROM products WHERE instr(name, '{query}') > 0"
    return db.execute(sql).fetchall()


def list_page(db, page=1, per_page=2):
    offset = page * per_page
    return db.execute("SELECT name, price FROM products LIMIT ? OFFSET ?",
                      (per_page, offset)).fetchall()
