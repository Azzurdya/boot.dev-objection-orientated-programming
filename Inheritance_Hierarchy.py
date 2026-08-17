class Human:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


## don't touch above this line
#                                    dosen't work :(


class Archer(Human):
    def __init__(self, name, num_arrows):
        super().__init__(name)
        self.__num_arrows = num_arrows

    def get_num_arrows(self):
        return self.__num_arrows

    def use_arrows(self, num):
        if self.__num_arrows <= 0:
            raise Exception("not enough arrows")
        self.__num_arrows -= num
        # return self.__num_arrows


class Crossbowman(Archer):
    def __init__(self, name, num_arrows):
        super().__init__(name, num_arrows)

    def triple_shot(self, target):
        self.use_arrows(3)
        return f"{target.name} was shot by 3 crossbow bolts"


"""
cr = Crossbowman("cr", 4)
print(cr.get_name())
print("hello")
if issubclass(Crossbowman, Archer):
    print("yes")
ar = Archer("ar", 5)
print(ar.get_name())
print("hello")
if issubclass(Archer, Human):
    print("yes")
"""
