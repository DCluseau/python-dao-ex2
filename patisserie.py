import threading
import time
import math
from abc import abstractmethod, ABC


class Commis(threading.Thread, ABC):
    @abstractmethod
    def __init__(self, name, recipient):
        threading.Thread.__init__(self)
        self.name = name
        self.recipient = recipient

class BatteurOeufs(Commis):
    def __init__(self, nb_oeufs, name, recipient):
        super().__init__(self, name, recipient)
        self.nb_oeufs = nb_oeufs

    def run(self):
        # on suppose qu'il faut 8 tours de batteur par œuf présent dans le bol
        nb_tours = self.nb_oeufs * 8
        for no_tour in range(1, nb_tours + 1):
            print(f"\tJe bats les {self.nb_oeufs} oeufs, tour n°{no_tour}")
            time.sleep(0.5)  # temps supposé d'un tour de batteur

class FondeurChocolat(Commis):
    def __init__(self, quantite, name, recipient):
        super().__init__(self, name, recipient)
        self.quantite = quantite  # en grammes

    def run(self):
        print("Je mets de l'eau à chauffer dans une bouilloire")
        time.sleep(8)
        print("Je verse l'eau dans une casserole")
        time.sleep(2)
        print("J'y pose le bol rempli de chocolat")
        time.sleep(1)
        # on suppose qu'il faut 1 tour de spatule par 10 g. de chocolat
        # présent dans le bol pour faire fondre le chocolat
        nb_tours = math.ceil(self.quantite / 10)
        for no_tour in range(1, nb_tours + 1):
            print(f"Je mélange {self.quantite} de chocolat à fondre, tour n°{no_tour}")
            time.sleep(1)  # temps supposé d'un tour de spatule

class Ingredient(ABC):
    @abstractmethod
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit

class Oeuf(Ingredient):
    def __init__(self, name, quantity, unit):
        super().__init__(self, name, quantity, unit)

class Chocolat(Ingredient):
    def __init__(self, name, quantity, unit):
        super().__init__(self, name, quantity, unit)

class Appareil:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = list(ingredients)

class Recipient:
    def __init__(self, name, appareil):
        self.name = name
        self.appareil = appareil


if __name__ == "__main__":
    batteur = BatteurOeufs(6, "batteur")
    fondeur = FondeurChocolat(200, "fondeur")
    fondeur_2 = FondeurChocolat(200, "fondeur n°2")
    batteur.start()
    fondeur.start()
    fondeur_2.start()
    batteur.join()
    fondeur.join()
    fondeur_2.join()
    print("\nJe peux à présent incorporer le chocolat aux oeufs")
