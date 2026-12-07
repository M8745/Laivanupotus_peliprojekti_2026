from tiedostot import lataa_ohjeet, lataa_tulokset, lataa_asetukset
from peli import Peli

def nayta_tulokset():
    tulokset = lataa_tulokset()
    if not tulokset:
        print("Ei vielä pelattuja pelejä.")
        return
    for t in tulokset:
        print(f"{t['paivamaara']}  {t['nimi']}  voittaja: {t['voittaja']}  laukaukset: {t['laukaukset']}")


def main():
    if lataa_asetukset() is None:
        return
    
    peli = Peli()

    while True:
        print("\n=== LAIVANUPOTUS ===")
        print("1. Pelaa")
        print("2. Ohjeet")
        print("3. Tulokset")
        print("4. Lopeta")
        valinta = input("Valinta: ").strip() 
      

        if valinta == "1":
            nimi = input("Anna nimesi: ").strip()
            print(f"Hei {nimi}! Laivanupotus alkaa.")
            peli.pelin_pelaaminen((nimi))
        elif valinta == "2":
            print(lataa_ohjeet())
        elif valinta == "3":
            nayta_tulokset()
        elif valinta == "4":
            print("Kiitos pelaamisesta!")
            break
        else:
            print("Virheellinen valinta.")


if __name__ == "__main__":
    main()