import json


class Cart:
    def __init__(self, items=[]):
        self.items = items

    def add_item(self, name, price, quantity=1):
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def remove_item(self, name):
        index = {item["name"]: i for i, item in enumerate(self.items)}
        del self.items[index[name]]

    def total(self, discount_percent=0):
        subtotal = sum(item["price"] for item in self.items)
        return subtotal - subtotal * discount_percent / 100

    def save(self, path):
        with open(path, "w") as f:
            json.dump(self.items, f)

    @classmethod
    def load(cls, path):
        with open(path) as f:
            return cls(json.load(f))
