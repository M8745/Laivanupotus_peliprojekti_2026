from random import randint
from string import ascii_uppercase


class Lauta:
    def __init__(self, koko: int):
        self.koko = koko
        self.ruudut = []

        self.aakkoset = []
        for kirjain in ascii_uppercase:
            self.aakkoset.append(kirjain)

        for y in range(koko):
            rivi = []
            for x in range(koko):
                rivi.append("~")
            self.ruudut.append(rivi)


    def koko(self):
        return self.koko


    def piirra(self):
        lauta_piirrettyna = "  "

        for x in range(self.koko):
            lauta_piirrettyna += str(x + 1) + " " 
        lauta_piirrettyna += "\n"

        for y in range(self.koko):
            lauta_piirrettyna += self.aakkoset[y] + " "
            for ruutu in self.ruudut[y]:
                if ruutu in ["~", "O", "X"]:
                    merkki = ruutu
                else:
                    merkki = "#"
                lauta_piirrettyna += merkki + " "
            lauta_piirrettyna += "\n"
        return lauta_piirrettyna


    def mahtuuko_laiva(self, pituus: int, x: int, y: int, suunta: str):
        for i in range(pituus):
            if suunta == "v":
                ruudut_x = x + i
                ruudut_y = y
            else:
                ruudut_x = x
                ruudut_y = y + i

            if ruudut_x < 0 or ruudut_y < 0 or ruudut_x >= self.koko or ruudut_y >= self.koko:
                return False
            elif self.ruudut[ruudut_y][ruudut_x] != "~":
                return False
            else:
                return True
            
        
    def laivan_lisays(pituus: int, x: int, y:int, suunta: str):
        pass


