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

class Goblin():
    def __init__(self):
        super().__init__("Goblin", (10, 12), (5, 10), (1,5))
        self.material_drops = [("Gold Coins", 90), ("Cloth", 55)]
        self.weapon_drops = [(GoblinDagger, 20),(GoblinHammer, 7)]

class GiantSpider():
    def __init__(self):
        super().__init__("Giant Spider", (15,20), (15,25), (1,4))
        self.material_drops = [("Spider Silk", 75), ("Spider Venom", 15)]
        self.weapon_drops = [(SpiderFangDagger, 25), (SpiderSilkCloak, 35)]

class Bear():
    def __init__(self):
        super().__init__("Bear", (20, 25), (10,15), (2, 4))
        self.material_drops = [("Bear Pelt", 85), ("Bear Claw", 45)]
        self.weapon_drops = [(BearClaws, 40), (BearPeltCloak, 15)]

class TreeFolk():
    def __init__(self):
        super().__init__("Tree Folk", (30, 35), (20, 25), (5, 7))
        self.material_drops = [("Tree Folk Branch", 45)]
        self.weapon_drops = [(TreeArmor, 25), (StaffOfEvergrowth, 20)]