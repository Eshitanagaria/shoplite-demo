from shoplite.cart import Cart
from shoplite.catalog import connect, list_page, search

db = connect()
print("Page 1:", list_page(db))
print("Search 'Mouse':", search(db, "Mouse"))

//hello
cart = Cart()
cart.add_item("Mouse", 599.0, 2)
print("Total:", cart.total())
