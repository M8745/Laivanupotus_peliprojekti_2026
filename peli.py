from lauta import Lauta
from tiedostot import lataa_asetukset, tallenna_tulos
from string import ascii_uppercase
import random
import datetime


class Peli:
    def __init__(self):
        asetukset = lataa_asetukset()
        self.laudan_koko = asetukset["laudan_koko"]
        self.laivat = asetukset["laivat"]
        self.valitsemattomat_ruudut = []


    def pelilaudat(self, pelaajan_lauta, tietokonevastustajan_lauta):
        tietokonevastustaja = tietokonevastustajan_lauta.nayta_lauta(False).split("\n")
        pelaaja = pelaajan_lauta.nayta_lauta().split("\n")
    
        vasen_otsikko = "Tietokonevastustajan lauta"
        oikea_otsikko = "Pelaajan lauta"

        vasen_leveys = len(tietokonevastustaja[0])
        oikea_leveys = len(pelaaja[0])

        vasen_otsikko = " " * ((vasen_leveys - len(vasen_otsikko)) // 2) + vasen_otsikko
        oikea_otsikko = " " * ((oikea_leveys - len(oikea_otsikko)) // 2) + oikea_otsikko

        print("\n" + "-" * (vasen_leveys + 6 + oikea_leveys))
        print(vasen_otsikko + " " * (vasen_leveys + 6 - len(vasen_otsikko)) + oikea_otsikko)
        print()

        for i in range(self.laudan_koko + 1):
            valit = " " * (vasen_leveys + 6 - len(tietokonevastustaja[i]))
            print(tietokonevastustaja[i] + valit + pelaaja[i])


    def valitse_ruutu(self):
        while True:
            valinta = input("Kirjoita ruudun koordinaatit (esim. A1): ")
            valinta = valinta.replace(" ", "")

            try:
                x = ascii_uppercase.index(valinta[0].upper())
                y = int(valinta[1:]) - 1
                return x, y
            except (ValueError, IndexError):
                print("Kirjoita koordinaatit muotoon kirjain ja numero, esim. A1")


    def mita_tapahtui(self, aktiivinen_pelaaja: str, laivan_nimi: str, tapahtuma: str, ruutu: tuple):
        mika_ruutu = f"{ascii_uppercase[ruutu[0]]}{ruutu[1] + 1}"
        if tapahtuma == "Ohi":
            print(f"{aktiivinen_pelaaja} ampui {mika_ruutu}: Ohi!")
        elif tapahtuma == "Osuma":
            print(f"{aktiivinen_pelaaja} ampui {mika_ruutu}: OSUMA!")
        else:
            print(f"{aktiivinen_pelaaja} ampui {mika_ruutu}: OSUMA, {laivan_nimi} upposi!")


    def pelaajan_vuoro(self, nimi: str, tietokonevastustajan_lauta: Lauta):
        ammuttu = False

        while not ammuttu:
            x, y = self.valitse_ruutu()
            try:
                tapahtuma, laivan_nimi = tietokonevastustajan_lauta.ampuminen(x, y)
                ammuttu = True
            except ValueError:
                print("Virheellinen valinta. Valitse uusi ruutu.")

        self.mita_tapahtui(nimi, laivan_nimi, tapahtuma, (x, y))
            


    def kaikki_ruudut(self):
        self.valitsemattomat_ruudut = []
        for y in range(self.laudan_koko):
            for x in range(self.laudan_koko):
                self.valitsemattomat_ruudut.append((x, y))


    def tietokonevastustajan_vuoro(self, pelaajan_lauta: Lauta):
        ruutu_valinta = random.choice(self.valitsemattomat_ruudut)
        self.valitsemattomat_ruudut.remove(ruutu_valinta)
        x, y = ruutu_valinta
        tapahtuma, laivan_nimi = pelaajan_lauta.ampuminen(x, y)
        self.mita_tapahtui("Tietokonevastustaja", laivan_nimi, tapahtuma, ruutu_valinta)


    def laivojen_sijoitus(self, pelaajan_lauta: Lauta, tietokonevastustajan_lauta: Lauta):
        pelaaja_sijoitus = pelaajan_lauta.laivan_lisays(self.laivat)
        tietokonevastustajan_sijoitus = tietokonevastustajan_lauta.laivan_lisays(self.laivat)
        return pelaaja_sijoitus and tietokonevastustajan_sijoitus


    def pelin_lopetus(self, pelaajan_nimi: str, pelin_voittaja: str, aloitus, pelatut_vuorot: int):        
        print(f"Pelin on voittanut: {pelin_voittaja}!")
        tallenna_tulos(pelaajan_nimi, pelin_voittaja, pelatut_vuorot)

    def pelin_pelaaminen(self, pelaajan_nimi: str):
        pelaajan_lauta = Lauta(self.laudan_koko)
        tietokonevastustaja_lauta = Lauta(self.laudan_koko)

        if not self.laivojen_sijoitus(pelaajan_lauta, tietokonevastustaja_lauta):
            print("Laivoja ei saatu sijoitettua. Tarkista asetustiedosto. Laudan kokoa tai laivojen määrää voi joutua muuttamaan.")
            return

        self.kaikki_ruudut()
        pelatut_vuorot = 0
        aloitus = datetime.datetime.now()
        pelin_voittaja = None

        while pelin_voittaja is None:
            pelatut_vuorot += 1
            self.pelilaudat(pelaajan_lauta, tietokonevastustaja_lauta)

            self.pelaajan_vuoro(pelaajan_nimi, tietokonevastustaja_lauta)
            if tietokonevastustaja_lauta.onko_laivat_upotettu():
                pelin_voittaja = pelaajan_nimi

            if pelin_voittaja is None:
                self.tietokonevastustajan_vuoro(pelaajan_lauta)
                if pelaajan_lauta.onko_laivat_upotettu():
                    pelin_voittaja = "Tietokonevastustaja"

        self.pelilaudat(pelaajan_lauta, tietokonevastustaja_lauta)
        self.pelin_lopetus(pelaajan_nimi, pelin_voittaja, aloitus, pelatut_vuorot)