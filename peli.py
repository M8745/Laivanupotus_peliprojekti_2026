from lauta import Lauta

class Peli:
    def __init__(self):
        pass

    def valitse_ruutu(self):
        while True:
            valinta = input("Kirjoita ruudun kordinaatit (x y): ")
            valinta_x_y = valinta.split()

            try:
                x = int(valinta_x_y[0]) - 1
                y = int(valinta_x_y[1])
            except ValueError:
                print("Kirjoita kordinaatit seuraavanlaisesti: A 1")
        
    def pelilaudat(self, pelaajan_lauta, tietokonevastustajan_lauta):
        print("Tietokonevastustajan lauta:")
        print(tietokonevastustajan_lauta.nayta_lauta())
        print("Pelaajan lauta:")
        print(pelaajan_lauta.nayta_lauta())

    def tulos(self):
        pass

    def pelaa_pelia(self):
        pass

    def pelaajan_vuoro(self):
        pass

    def tietokonevastustajan_vuoro(self):
        pass