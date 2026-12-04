import random
#from enemy_class import Wolf, Goblin, GiantSpider, Bear, TreeFolk
locations = ['Forest', 'Jungle', 'Mansion', 'Tavern', 'Grasslands', 'Desert', 'Cave']

class Forest:
    def __init__(self):
        self.name = random.choice(['Ivory Woods', 'Brentnach Woodland', 'Bextawa Timberland', 
                                   'Croywin Woods', 'Lemdale Thicket', 'Hebland Woods'])
        self.type = "Forest"
        
    def enemy_type():
        print("huh")
        #enemy_types = [Wolf, Goblin, GiantSpider, Bear, TreeFolk]
        
