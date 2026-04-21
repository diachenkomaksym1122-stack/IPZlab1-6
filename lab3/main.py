
from alphabet import EngAlphabet
from human_house import Human, SmallHouse
from apple_garden import AppleTree, Gardener

# Alphabet test
eng = EngAlphabet()
eng.print_alphabet()
print(eng.letters_num())
print(eng.is_en_letter("J"))
print(eng.example())

# Human test
Human.default_info()
h = Human("Ivan", 25, 1000)
h.info()
house = SmallHouse()
h.buy_house(house)
h.earn_money(100000)
h.buy_house(house)
h.info()

# Apple test
tree = AppleTree(3)
gardener = Gardener("John", tree)
gardener.work()
gardener.harvest()
gardener.work()
gardener.harvest()
