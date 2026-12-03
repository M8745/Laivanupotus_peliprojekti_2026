from random import randint, choice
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


    def piirra(self):
        lauta_piirrettyna = "  "

        for x in range(self.koko):
            lauta_piirrettyna += str(x + 1) + " " * (3 - len(str(x + 1)))
        lauta_piirrettyna += "\n"

        for y in range(self.koko):
            lauta_piirrettyna += self.aakkoset[y] + " "
            for ruutu in self.ruudut[y]:
                if ruutu in ["~", "O", "X"]:
                    merkki = ruutu
                else:
                    merkki = "#"
                lauta_piirrettyna += merkki + "  "
            lauta_piirrettyna += "\n"
            
        return lauta_piirrettyna

    def onko_ruutu_vapaa(self, x: int, y: int):
        if x < 0 or y < 0 or x >= self.koko or y >= self.koko:
            return True
        
        return self.ruudut[y][x] == "~"

    def mahtuuko_laiva(self, pituus: int, x: int, y: int, suunta: str):
        for i in range(pituus):
            if suunta == "vaaka":
                ruudut_x = x + i
                ruudut_y = y
            else:
                ruudut_x = x
                ruudut_y = y + i

            if ruudut_x < 0 or ruudut_y < 0 or ruudut_x >= self.koko or ruudut_y >= self.koko:
                return False

            if not self.onko_ruutu_vapaa(ruudut_x, ruudut_y):
                return False
            if not self.onko_ruutu_vapaa(ruudut_x + 1, ruudut_y):
                return False
            if not self.onko_ruutu_vapaa(ruudut_x - 1, ruudut_y):
                return False
            if not self.onko_ruutu_vapaa(ruudut_x, ruudut_y + 1):
                return False
            if not self.onko_ruutu_vapaa(ruudut_x, ruudut_y - 1):
                return False
            
        return True
            
        
    def laivan_lisays(self, laivat):
        for laiva in laivat:
            pituus = laiva["pituus"]
            kpl_maara = 1

            while kpl_maara <= laiva["maara"]:
                nimi = laiva["nimi"]
                if laiva["maara"] > 1:
                    nimi = laiva["nimi"] + " " + str(kpl_maara)

                sijoitettu = False
                yritykset = 0

                while not sijoitettu and yritykset < 2000:
                    x = randint(0, self.koko -1)
                    y = randint(0, self.koko -1)
                    suunta = choice(["vaaka", "pysty"])
                    yritykset += 1

                    if self.mahtuuko_laiva(pituus, x, y, suunta):
                        i = 0
                        while i < pituus:
                            if suunta == "vaaka":
                                self.ruudut[y][x + i] = nimi
                            else:
                                self.ruudut[y + i][x] = nimi
                            i += 1
                        sijoitettu = True

                if not sijoitettu:
                    return False
                kpl_maara += 1

        return True


    def onko_laivat_upotettu(self):
        for rivi in self.ruudut:
            for ruutu in rivi:
                if ruutu not in ["~", "O", "X"]:
                    return False
                
        return True

    def onko_laiva_jaljella(self, nimi: str):
        for rivi in self.ruudut:
            if nimi in rivi:
                return True
            
        return False

    def ampuminen(self, x: int, y: int):
        if x < 0 or y < 0 or x >= self.koko or y >= self.koko:
            raise ValueError("Laudan ulkopuolelle ei voi ampua!")

        ruutu = self.ruudut[y][x]
        if ruutu == "O" or ruutu == "X":
            raise ValueError("Tähän ruutuun on jo ammuttu!")

        laivan_nimi = ""

        if ruutu == "~":
            self.ruudut[y][x] = "O"
            tulos = "Ohi!"
        else:
            laivan_nimi = ruutu
            self.ruudut[y][x] = "X"
            if self.onko_laiva_jaljella(laivan_nimi):
                tulos = "Osuma!"
            else:
                tulos = "Upotus!"
        
        return tulos, laivan_nimi


if __name__ == "__main__":

    laivat = [{"nimi": "Lentotukialus", "pituus": 5, "maara": 1}, {"nimi": "Taistelulaiva", "pituus": 4, "maara": 1}, {"nimi": "Risteilijä", "pituus": 3, "maara": 2}, {"nimi": "Hävittäjä", "pituus": 2, "maara": 1}, {"nimi": "Sukellusvene", "pituus": 1, "maara": 1}]

    lauta = Lauta(10)

    for laiva in laivat:
        lauta.laivan_lisays(laivat)

    print(lauta.piirra())
    print(lauta.ampuminen(0, 5)) 
    print(lauta.ampuminen(2, 2))   
    print(lauta.ampuminen(1, 0))   
    print(lauta.onko_laivat_upotettu())   
    print(lauta.piirra())

