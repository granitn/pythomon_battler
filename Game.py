
from pythomon_game.PythoBuilder import PythoBuilder
import random
from pythomon_game.GameState import GameState
from pythomon_game.GameUI import GameUI
import readchar

# from pathlib import Path
# base = Path(__file__).parent
# path_file = base / "pythomon_data.json"
#
# with open( path_file, "r") as file:
#     pokemon_list = json.load(file)

# pythomon_liste = [
#     {"name": "Bulbasaur", "hp": 45},
#     {"name": "Charmander", "hp": 39},
#     {"name": "Squirtle", "hp": 44},
#     {"name": "Pikachu", "hp": 35},
#     {"name": "Jigglypuff", "hp": 115},
#     {"name": "Meowth", "hp": 40},
#     {"name": "Psyduck", "hp": 50},
#     {"name": "Machop", "hp": 70},
#     {"name": "Geodude", "hp": 40},
#     {"name": "Snorlax", "hp": 160}
# ]
#
# angriffe = [
#     {"name": "Tackle", "dmg": 40},
#     {"name": "Kratzer", "dmg": 40},
#     {"name": "Glut", "dmg": 40},
#     {"name": "Aquaknarre", "dmg": 40},
#     {"name": "Donnerschock", "dmg": 40},
#     {"name": "Rasierblatt", "dmg": 55},
#     {"name": "Rankenhieb", "dmg": 45},
#     {"name": "Biss", "dmg": 60},
#     {"name": "Flügelschlag", "dmg": 60},
#     {"name": "Blubbstrahl", "dmg": 65},
#     {"name": "Feuerzahn", "dmg": 65},
#     {"name": "Schaufler", "dmg": 80},
#     {"name": "Hyperzahn", "dmg": 80},
#     {"name": "Donnerblitz", "dmg": 90},
#     {"name": "Flammenwurf", "dmg": 90},
#     {"name": "Surfer", "dmg": 90},
#     {"name": "Psychokinese", "dmg": 90},
#     {"name": "Erdbeben", "dmg": 100},
#     {"name": "Hydropumpe", "dmg": 110},
#     {"name": "Feuersturm", "dmg": 110}
# ]



class Game:
    # def __init__(self,pythomon_base: list[dict] ):#, angriffe_base: list[dict]):
    #     self.spieler_ptm = PythoBuilder.generate_random_pythomon(pythomon_base) #, angriffe_base)
    #     self.gegner_ptm  = PythoBuilder.generate_random_pythomon(pythomon_base)#, angriffe_base)
    #     self.is_running = True
    #     self.aktiver_spieler = self.spieler_ptm

    def __init__(self,):
        self.game_state = GameState()
        self.ui = GameUI(self.game_state)

    def player_turn(self):
        self.game_state.aktiver_spieler = "player"
        print(f"Spieler zug")
        self.ui.display_attacks()

        choice = self.ui.await_choice()

        attack = self.game_state.spieler_ptm.angriffe[choice - 1]
        self.game_state.gegner_ptm.take_dmg(attack.dmg)
        print(f"---------------------------------"
              f"\n{self.game_state.spieler_ptm.name} benutzt {attack.name}!!"
              f"\n{self.game_state.gegner_ptm.name} nimmt {attack.dmg} schaden!\n")
        if not self.game_state.gegner_ptm.alive:
            print(f"{self.game_state.gegner_ptm.name} has fainted")

        # def finish_check(self):
        if not self.game_state.spieler_ptm.alive or not self.game_state.gegner_ptm.alive:
            self.game_state.is_running = False

    def enemy_turn(self):
        self.game_state.aktiver_spieler = "enemy"
        print("Gegner Zug")
        attack = random.choice(self.game_state.gegner_ptm.angriffe)
        self.game_state.spieler_ptm.take_dmg(attack.dmg)
        print(f"{self.game_state.gegner_ptm.name} benutzt {attack.name}!!"
              f"\n{self.game_state.spieler_ptm.name} nimmt {attack.dmg} schaden!\n")
        if not self.game_state.spieler_ptm.alive:
            print(f"{self.game_state.spieler_ptm.name} has fainted")
        # def finish_check(self):
        if not self.game_state.spieler_ptm.alive or not self.game_state.gegner_ptm.alive:
            self.game_state.is_running = False

    def finish_check(self):
        if not self.game_state.is_running:
            if self.game_state.spieler_ptm.hp <= 0:
                self.ui.display_lose()
            else:
                self.ui.display_win()
            return True
        return False

    # def finish_check(self):
    #     if not self.game_state.spieler_ptm.alive or not self.game_state.gegner_ptm.alive:
    #         self.game_state.is_running = False

    def start_fresh_game(self):
        self.game_state.assign_random_monster()
        self.game_state.aktiver_spieler = "player"

        while self.game_state.is_running:
            self.ui.clear_screen()
            self.ui.display_status()

            self.player_turn()
            if self.finish_check():
                break
            print("[Space to Continue]")
            self.ui.await_space()


            self.ui.clear_screen()
            self.ui.display_status()
            self.enemy_turn()
            if self.finish_check():
                break
            print("[Space to Continue]")
            self.ui.await_space()

            #self.finish_check()
            #self.ui.display_status()



game = Game()
game.start_fresh_game()


    # def display_attacks(self):
    #     print(f"choose your {self.game_state.spieler_ptm.name}'s attack:")
    #     for i,angriff in enumerate(self.game_state.spieler_ptm.angriffe, 1):
    #         print(f"{i}. {angriff.name} ({angriff.dmg})")

    # def display_status(self):
    #     print(f"{self.game_state.gegner_ptm.name}: HP {self.game_state.gegner_ptm.hp}")
    #     print(f"\n{self.game_state.spieler_ptm.name}: HP {self.game_state.spieler_ptm.hp}")

    # def player_turn(self):
    #     self.game_state.aktiver_spieler = "player"
    #     choice = int(input("choose the Attack:  "))
    #     attack = self.game_state.spieler_ptm.angriffe[choice - 1]
    #     self.game_state.gegner_ptm.take_dmg(attack.dmg)
    #     print(f"{self.game_state.spieler_ptm.name} benutzt {attack.name}!!"
    #           f"\n{self.game_state.gegner_ptm.name} nimmt {attack.dmg} schaden!\n")
