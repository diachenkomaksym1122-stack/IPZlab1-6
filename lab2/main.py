
import random
from datetime import date

# 1. Bank
class Bank:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Недостатньо коштів")

    def show_balance(self):
        print(f"Баланс: {self.balance}")


# 2. Coin
class Coin:
    def __init__(self):
        self.sideup = random.choice(["heads", "tails"])

    def toss(self):
        self.sideup = random.choice(["heads", "tails"])
        return self.sideup


# 3. Car
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.speed = 0

    def accelerate(self):
        self.speed += 5

    def brake(self):
        self.speed = max(0, self.speed - 5)

    def get_speed(self):
        return self.speed


# 4. Dog + inheritance
class Dog:
    mammal = True

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Dog: {self.name}, Age: {self.age}")

    def bark(self):
        print("Woof!")


class Shepherd(Dog):
    nature = "loyal"
    breed = "German Shepherd"

    def guard(self):
        print("Guarding!")


class Bulldog(Dog):
    nature = "calm"
    breed = "Bulldog"

    def sleep(self):
        print("Sleeping...")


class Pets:
    def __init__(self, animals):
        self.animals = animals

    def show(self):
        for a in self.animals:
            a.info()


# 5. Buffer
class Buffer:
    def __init__(self):
        self.data = []

    def add(self, *a):
        self.data.extend(a)
        while len(self.data) >= 5:
            print(sum(self.data[:5]))
            self.data = self.data[5:]

    def get_current_part(self):
        return self.data


# 6. Custom Exception
class NameTooShortError(ValueError):
    pass


def check_name(name):
    if len(name) < 10:
        raise NameTooShortError("Ім'я повинно містити не менше 10 символів")


# 7. Roman converter
class DecimalToRoman:
    def convert(self, num):
        val = [
            1000,900,500,400,100,90,50,40,10,9,5,4,1
        ]
        syb = [
            "M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"
        ]
        roman = ""
        i = 0
        while num > 0:
            for _ in range(num // val[i]):
                roman += syb[i]
                num -= val[i]
            i += 1
        return roman


class RomanToDecimal:
    def convert(self, s):
        roman = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        total = 0
        prev = 0
        for char in reversed(s):
            value = roman[char]
            if value < prev:
                total -= value
            else:
                total += value
            prev = value
        return total


# 8. Shop
class Shop:
    def __init__(self, shop_name, store_type):
        self.shop_name = shop_name
        self.store_type = store_type
        self.number_of_units = 0

    def describe_shop(self):
        print(self.shop_name, self.store_type)

    def open_shop(self):
        print("Shop is open")

    def set_number_of_units(self, num):
        self.number_of_units = num

    def increment_number_of_units(self, num):
        self.number_of_units += num


class Discount(Shop):
    def __init__(self, name, type_, products):
        super().__init__(name, type_)
        self.discount_products = products

    def get_discount_products(self):
        print(self.discount_products)


# 9. User system
class User:
    def __init__(self, first_name, last_name, email, nickname, newsletter):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.nickname = nickname
        self.newsletter = newsletter
        self.login_attempts = 0

    def describe_user(self):
        print(self.first_name, self.last_name)

    def greeting_user(self):
        print(f"Hello, {self.first_name}")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


class Privileges:
    def __init__(self):
        self.privileges = [
            "add message",
            "delete users",
            "ban users"
        ]

    def show_privileges(self):
        print(self.privileges)


class Admin(User):
    def __init__(self, first_name, last_name, email, nickname, newsletter):
        super().__init__(first_name, last_name, email, nickname, newsletter)
        self.priv = Privileges()


# ===== TEST =====
if __name__ == "__main__":
    # Bank
    b = Bank(100)
    b.deposit(50)
    b.withdraw(30)
    b.show_balance()

    # Coin
    c = Coin()
    for _ in range(5):
        print(c.toss())

    # Car
    car = Car("BMW", "X5", 2020)
    for _ in range(5):
        car.accelerate()
        print(car.get_speed())
    for _ in range(5):
        car.brake()
        print(car.get_speed())

    # Dogs
    d1 = Shepherd("Rex", 5)
    d2 = Bulldog("Bob", 3)
    pets = Pets([d1, d2])
    pets.show()

    # Buffer
    buf = Buffer()
    buf.add(1,2,3)
    buf.add(4,5,6,7)

    # Exception
    try:
        check_name("Ivan")
    except Exception as e:
        print(e)

    # Roman
    print(DecimalToRoman().convert(58))
    print(RomanToDecimal().convert("LVIII"))

    # Shop
    shop = Shop("MyShop", "Online")
    shop.describe_shop()
    shop.open_shop()

    # User/Admin
    admin = Admin("Admin", "User", "a@mail.com", "admin", True)
    admin.priv.show_privileges()
