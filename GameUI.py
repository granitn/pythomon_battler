

from readchar import key

from pythomon_game.GameState import GameState
import readchar
class GameUI:
    def __init__(self,game_state: GameState):
        self.game_state = game_state

    def display_attacks(self):
        print(f"choose your {self.game_state.spieler_ptm.name}'s attack:")
        for i,angriff in enumerate(self.game_state.spieler_ptm.angriffe, 1):
            print(f"{i}. {angriff.name} ({angriff.dmg})")

    def display_status(self):
        print("_--__--__--__--__--__--_")
        print("Enemy Monster")
        print(f"{self.game_state.gegner_ptm.name}: {self.game_state.gegner_ptm.hp}HP")
        print("\nYour Monster")
        print(f"{self.game_state.spieler_ptm.name}: {self.game_state.spieler_ptm.hp}HP")
        print("_--__--__--__--__--__--_")


    def await_choice(self):
        while True:
            pressed_key = readchar.readkey()
            if pressed_key in ["1", "2", "3", "4"]:
                return int(pressed_key)
            else:
                print("please choose only availiable options")


    def await_space(self):
        while True:
            key = readchar.readkey()
            if key == readchar.key.SPACE:
                return

    def clear_screen(self):
        print("\033[2J\033[H", end="", flush=True)

    def display_win(self):
        self.clear_screen()
        print("========================================================================")
        print("   __     ______  _    _  __          ______  _   _ _ _ ")
        print("   \\ \\   / / __ \\| |  | | \\ \\        / / __ \\| \\ | | | |")
        print("    \\ \\_/ / |  | | |  | |  \\ \\  /\\  / / |  | |  \\| | | |")
        print("     \\   /| |  | | |  | |   \\ \\/  \\/ /| |  | | . ` | | |")
        print("      | | | |__| | |__| |    \\  /\\  / | |__| | |\\  |_|_|")
        print("      |_|  \\____/ \\____/      \\/  \\/   \\____/|_| \\_(_(_)")
        print("                                                        ")
        print("========================================================================")
        print(f"             🏆 Gratulation! Dein {self.game_state.spieler_ptm.name} hat gewonnen! 🏆")


    def display_lose(self):
        self.clear_screen()
        print("========================================================================")
        print("  _____          __  __ ______    ____     ______ _____  ")
        print(" / ____|   /\\   |  \\/  |  ____|  / __ \\   |  ____|  __ \\ ")
        print("| |  __   /  \\  | \\  / | |__    | |  | |  | |__  | |__) |")
        print("| | |_ | / /\\ \\ | |\\/| |  __|   | |  | |  |  __| |  _  / ")
        print("| |__| |/ ____ \\| |  | | |____  | |__| |  | |____| | \\ \\ ")
        print(" \\_____/_/    \\_\\_|  |_|______|  \\____/   |______|_|  \\_\\")
        print("                                                        ")
        print("========================================================================")
        print(f"             💀 Dein {self.game_state.spieler_ptm.name} ist ohnmächtig geworden... 💀")

