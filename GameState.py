from pythomon_game.PythoBuilder import PythoBuilder
from pythomon_game.Pythomon import Pythomon

class GameState:
    def __init__(self):
        self.spieler_ptm: Pythomon | None = None
        self.gegner_ptm: Pythomon | None = None
        self.is_running = True
        self.aktiver_spieler = "player"
        self.pytho_base = None

    def assign_random_monster(self):
        self.pytho_base = PythoBuilder.load_pythomon_base()
        self.spieler_ptm = PythoBuilder.generate_random_pythomon(self.pytho_base)
        self.gegner_ptm = PythoBuilder.generate_random_pythomon(self.pytho_base)

