from abc import ABC, abstractmethod
import math

class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"

class Cercle(Forme):
    def __init__(self, rayon):
        if rayon <= 0:
            raise ValueError("Le rayon doit être positif.")
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2

class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        if largeur <= 0 or hauteur <= 0:
            raise ValueError("La largeur et la hauteur doivent être positives.")
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur

class Triangle(Forme):
    def __init__(self, base, hauteur):
        if base <= 0 or hauteur <= 0:
            raise ValueError("La base et la hauteur doivent être positives.")
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur

if __name__ == "__main__":
    formes = [Cercle(3), Rectangle(4, 5), Triangle(6, 2)]
    for forme in formes:
        print(forme)
