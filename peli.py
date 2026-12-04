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
        tietokonevastustaja = tietokonevastustajan_lauta.nayta_lauta().split("\n")
        pelaaja = pelaajan_lauta.nayta_lauta().split("\n")

        otsikko = "Tietokonevastustajan lauta"
        leveys = len(tietokonevastustaja[0]) + 6

        print()
        print(otsikko + " " * (leveys - len(otsikko)) + "Pelaajan lauta")

        for i in range(self.laudan_koko + 1):
            vasen_puoli = tietokonevastustaja[i]
            oikea_puoli = pelaaja[i]
            valit = " " * (leveys - len(vasen_puoli))
            print(vasen_puoli + valit + oikea_puoli)


    def valitse_ruutu(self):
        while True:
            valinta = input("Kirjoita ruudun kordinaatit (esim. A1): ")
            valinta = valinta.replace(" ", "")

            try:
                x = ascii_uppercase.index(valinta[0].upper())
                y = int(valinta[1]) - 1
            except ValueError:
                print("Kirjoita kordinaatit muotoon kirjain ja numero, esim. A1")


    def mita_tapahtui(self, aktiivinen_pelaaja: str, laivan_nimi: str, tapahtuma: str, ruutu: tuple):
        mika_ruutu = f"{ruutu[0] + 1},{ruutu[1] + 1}"
        if tapahtuma == "Ohi":
            print(f"{aktiivinen_pelaaja} ampui ruutua {mika_ruutu}: Ohi! ")
        elif tapahtuma == "Osuma":
            print(f"{aktiivinen_pelaaja} ampui ruutua {mika_ruutu}: Osuma laivaan!")
        else:
            print(f"{aktiivinen_pelaaja} ampui ruutua {mika_ruutu}: Osuma ja {laivan_nimi} on upotettu!")


    def pelaajan_vuoro(self, nimi: str, tietokonevastustajan_lauta: Lauta):
        ammuttu = False

        while not ammuttu:
            valittu_ruutu = self.valitse_ruutu()
            try:
                tapahtuma, laivan_nimi = tietokonevastustajan_lauta.ampuminen((valittu_ruutu[0], valittu_ruutu[1]))
            except ValueError:
                print("Virheellinen valinta. Valitse uusi ruutu.")

        self.mita_tapahtui(nimi, laivan_nimi, tapahtuma, valittu_ruutu)
            


    def kaikki_ruudut(self):
        self.valitsemattomat_ruudut = []
        for y in range(self.laudan_koko):
            for x in range(self.laudan_koko):
                self.valitsemattomat_ruudut.append((x, y))


    def tietokonevastustajan_vuoro(self, pelaajan_lauta: Lauta):
        ruutu_valinta = random.choice(self.valitsemattomat_ruudut)
        self.valitsemattomat_ruudut.remove(ruutu_valinta)
        tapahtuma, laivan_nimi = pelaajan_lauta.ampuminen((ruutu_valinta[0], ruutu_valinta[1]))
        self.mita_tapahtui("Tietokonevastustaja", laivan_nimi, tapahtuma, ruutu_valinta)


    def laivojen_sijoitus(self, pelaajan_lauta: Lauta, tietokonevastustajan_lauta: Lauta):
        pelaaja_sijoitus = pelaajan_lauta.laivan_lisays(self.laivat)
        tietokonevastustajan_sijoitus = tietokonevastustajan_lauta.laivan_lisays(self.laivat)
        return pelaaja_sijoitus and tietokonevastustajan_sijoitus


    def pelin_lopetus(self, pelaajan_nimi: str, pelin_voittaja: str, aloitus, pelatut_vuorot: int):
        pelin_kesto = (datetime.datetime.now() - aloitus).seconds

        print(f"Pelin on voittanut: {pelin_voittaja}!")

        tallenna_tulos(aloitus.strftime("%d.%m.%Y %H:%M")), pelaajan_nimi, pelin_voittaja, pelatut_vuorot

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

        self.pelin_lopetus(pelaajan_nimi, pelin_voittaja, aloitus, pelatut_vuorot)