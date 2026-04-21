import unittest
from shop import Shop, Discount

class TestShop(unittest.TestCase):

    def setUp(self):
        self.shop = Shop("TestShop", "Online")

    def test_attributes(self):
        self.assertEqual(self.shop.shop_name, "TestShop")
        self.assertEqual(self.shop.store_type, "Online")

    def test_number_of_units(self):
        self.shop.set_number_of_units(10)
        self.assertEqual(self.shop.number_of_units, 10)

        self.shop.increment_number_of_units(5)
        self.assertEqual(self.shop.number_of_units, 15)

    def test_discount(self):
        d = Discount("DShop", "Online", ["item1"])
        self.assertIn("item1", d.get_discount_products())


if __name__ == "__main__":
    unittest.main()
