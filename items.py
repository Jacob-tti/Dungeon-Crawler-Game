import random

class Weapon:
    def __init__(self, name, bonus_range):
        self.name = name
        self.attack_bonus = round(random.uniform(*bonus_range), 1)

class ChippedFangDagger(Weapon):
    def __init__(self):
        super().__init__("Chipped Fang Dagger", (1, 3))

class Moonfang(Weapon):
    def __init__(self):
        super().__init__("Moonfang", (9, 12))