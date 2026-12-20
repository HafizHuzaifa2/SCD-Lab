import unittest

class ShoppingCart:
    def __init__(self,item,price,qty):
        self.item = {}
        self.price = price
        self.qty = qty
    
    def add_item(self,item,price):
        
    # def add_item(name,price,qty):


class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        self.cart = ShoppingCart()

    def test_add_item(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.assertEqual(self.cart.get_item_count(), 2)
        self.assertEqual(self.cart.get_total(), 2000)

    def test_add_multiple_items(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.cart.add_item("Mouse", 50, 3)

        self.assertEqual(self.cart.get_item_count(), 5)
        self.assertEqual(self.cart.get_total(), 2150)

    def test_add_same_product_updates_quantity(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.cart.add_item("Laptop", 1000, 3)

        self.assertEqual(self.cart.get_item_count(), 3)
        self.assertEqual(self.cart.get_total(), 3000)

    def test_add_item_with_zero_price(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Laptop", 0, 1)

    def test_add_item_with_negative_price(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Laptop", -100, 1)

    def test_add_item_with_zero_quantity(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Laptop", 1000, 0)

    def test_add_item_with_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Laptop", 1000, -2)

    def test_remove_item(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.cart.remove_item("Laptop")

        self.assertEqual(self.cart.get_item_count(), 0)
        self.assertEqual(self.cart.get_total(), 0)

    def test_remove_nonexistent_item(self):
        with self.assertRaises(KeyError):
            self.cart.remove_item("Phone")

    def test_get_total_empty_cart(self):
        self.assertEqual(self.cart.get_total(), 0)

    def test_get_item_count_empty_cart(self):
        self.assertEqual(self.cart.get_item_count(), 0)

    def test_apply_discount(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.cart.apply_discount(10)

        self.assertEqual(self.cart.get_total(), 1800)

    def test_apply_100_percent_discount(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.cart.apply_discount(100)

        self.assertEqual(self.cart.get_total(), 0)

    def test_apply_zero_percent_discount(self):
        self.cart.add_item("Laptop", 1000, 2)
        self.cart.apply_discount(0)

        self.assertEqual(self.cart.get_total(), 2000)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            self.cart.apply_discount(-10)

    def test_discount_above_100(self):
        with self.assertRaises(ValueError):
            self.cart.apply_discount(110)

    def test_discount_on_empty_cart(self):
        self.cart.apply_discount(20)
        self.assertEqual(self.cart.get_total(), 0)


if __name__ == "__main__":
    unittest.main()