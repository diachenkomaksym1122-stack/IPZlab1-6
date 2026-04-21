
class Apple:
    states = ["None", "Flower", "Green", "Red"]

    def __init__(self, index):
        self._index = index
        self._state = 0

    def grow(self):
        if self._state < len(self.states) - 1:
            self._state += 1

    def is_ripe(self):
        return self._state == len(self.states) - 1


class AppleTree:
    def __init__(self, count):
        self.apples = [Apple(i) for i in range(count)]

    def grow_all(self):
        for a in self.apples:
            a.grow()

    def all_are_ripe(self):
        return all(a.is_ripe() for a in self.apples)

    def give_away_all(self):
        self.apples = []


class Gardener:
    def __init__(self, name, tree):
        self.name = name
        self._tree = tree

    def work(self):
        self._tree.grow_all()

    def harvest(self):
        if self._tree.all_are_ripe():
            print("Harvesting!")
            self._tree.give_away_all()
        else:
            print("Apples are not ripe!")

    @staticmethod
    def apple_base():
        print("Apple stages: None -> Flower -> Green -> Red")
