import unittest

from shoplite.cart import Cart


class TestCart(unittest.TestCase):
    def test_single_item(self):
        cart = Cart([])
        cart.add_item("Mouse", 599.0)
        self.assertEqual(cart.total(), 599.0)


if __name__ == "__main__":
    unittest.main()
