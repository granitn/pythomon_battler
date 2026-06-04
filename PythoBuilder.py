import json
import random
from typing import Optional
from pythomon_game.Angriff import Angriff
from pythomon_game.Pythomon import Pythomon
from pathlib import Path


class PythoBuilder:

    @staticmethod
    def load_pythomon_base() -> list[dict]:
        base_path = Path(__file__).parent
        f_path = base_path / "pythomon_data.json"

        with open(f_path) as data:
            pythomon_base = json.load(data)
        return pythomon_base

    @staticmethod
    def generate_random_pythomon(pokemon_base: list[dict]):
        pokemon = random.choice(pokemon_base)
        angriffe_liste = []

        for angriff in pokemon["angriffe"]:
            angriffe_liste.append(Angriff(angriff["name"], angriff["dmg"]))

        return Pythomon(pokemon["name"], pokemon["hp"], angriffe_liste)
    # @staticmethod
    # def generate_random_pythomon(pokemon_base: list[dict],angriffe_base : list[dict]):
    #     pokemon = random.choice(pokemon_base)
    #     angriffe_liste = []
    #     while len(angriffe_liste) <= 3:
    #         r_angriff = random.choice(angriffe_base)
    #         vorhanden = [angriff.name for angriff in angriffe_liste]
    #         if r_angriff in vorhanden:
    #             continue
    #         angriffe_liste.append(Angriff(r_angriff["name"],r_angriff["dmg"]))
    #
    #     return Pythomon(pokemon["name"],pokemon["hp"],angriffe_liste)


