import random
class Enemy():
    def __init__(self):
        self.health
        self.attack
        self.defense

class Wolf():
    def __init__(self):
        super().__init__("Wolf", (15, 20), (6, 8), (1, 2))
        self.material_drops = [("Wolf Pelt", 80), ("Wolf Fang", 25)]
        self.weapon_drops = [(ChippedFangDagger, 20),(Moonfang, 1)]