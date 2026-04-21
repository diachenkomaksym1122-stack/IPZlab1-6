class Shop:
    def __init__(self, shop_name, store_type):
        self.shop_name = shop_name
        self.store_type = store_type
        self.number_of_units = 0

    def describe_shop(self):
        return f"{self.shop_name} - {self.store_type}"

    def open_shop(self):
        return "Магазин відкритий"

    def set_number_of_units(self, number):
        if number >= 0:
            self.number_of_units = number

    def increment_number_of_units(self, increment):
        if increment > 0:
            self.number_of_units += increment


class Discount(Shop):
    def __init__(self, shop_name, store_type, discount_products=None):
        super().__init__(shop_name, store_type)
        self.discount_products = discount_products or []

    def get_discount_products(self):
        return self.discount_products
