class Angriff:
    def __init__(self, name: str, dmg: int):
        self.name = name
        self.dmg = dmg

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, name: str):
        self.__name = name

    @property
    def dmg(self):
        return self.__dmg
    @dmg.setter
    def dmg(self, dmg: int):
        self.__dmg = dmg