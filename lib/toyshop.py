from lib.toy import Toy

class ToyShop:
    def __init__(self, name):
        self.name = name
        self.toys = []
    
    def add_toy(self, toy):
        if not isinstance(toy, Toy):
            raise TypeError('Can only add Toy instances to a ToyShop!')
        self.toys.append(toy)

    def view_toys(self):
        return self.toys
