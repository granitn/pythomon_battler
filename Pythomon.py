class Pythomon:
    def __init__(self, name: str, hp: int, angriffe: list[Angriff]):
        self.name = name
        self.hp = hp
        self.angriffe = angriffe



    def take_dmg(self, dmg: int):
        self.hp -= (dmg * 0.4)

    @property
    def alive(self):
         return self.hp > 0

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, name: str):
        self.__name = name

    @property
    def hp(self):
        return self.__hp
    @hp.setter
    def hp(self, hp: int):
        self.__hp = hp

    @property
    def angriffe(self):
        return self.__angriffe
    @angriffe.setter
    def angriffe(self , angriffe: list[Angriff]):
        self.__angriffe = angriffe
