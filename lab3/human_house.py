
class House:
    def __init__(self, area=100, price=100000):
        self._area = area
        self._price = price

    def final_price(self, discount):
        return self._price * (1 - discount/100)


class SmallHouse(House):
    def __init__(self, price=50000):
        super().__init__(40, price)


class Human:
    default_name = "NoName"
    default_age = 0

    def __init__(self, name, age, money=0, house=None):
        self.name = name
        self.age = age
        self._money = money
        self._house = house

    def info(self):
        print(self.name, self.age, self._house, self._money)

    @staticmethod
    def default_info():
        print(Human.default_name, Human.default_age)

    def __make_deal(self, house, price):
        self._money -= price
        self._house = house

    def earn_money(self, amount):
        self._money += amount

    def buy_house(self, house, discount=10):
        price = house.final_price(discount)
        if self._money >= price:
            self.__make_deal(house, price)
        else:
            print("Not enough money!")
