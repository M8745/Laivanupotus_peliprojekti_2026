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
            if suunta == "vaaka":
                ruudut_x = x + i
                ruudut_y = y
            else:
                ruudut_x = x
                ruudut_y = y + i

            if ruudut_x < 0 or ruudut_y < 0 or ruudut_x >= self.koko or ruudut_y >= self.koko:
                return False
            if self.ruudut[ruudut_y][ruudut_x] != "~":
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

                while not sijoitettu and yritykset < 1000:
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

    def ampuminen(self, x: int, y: int):
        pass


if __name__ == "__main__":

    laivat = [{"nimi": "Lentotukialus", "pituus": 5, "maara": 1}, {"nimi": "Taistelulaiva", "pituus": 4, "maara": 1}, {"nimi": "Risteilijä", "pituus": 3, "maara": 2}, {"nimi": "Hävittäjä", "pituus": 2, "maara": 1}, {"nimi": "Sukellusvene", "pituus": 1, "maara": 1}]

    lauta = Lauta(10)
    for laiva in laivat:
        lauta.laivan_lisays(laivat)
    print(lauta.piirra())
