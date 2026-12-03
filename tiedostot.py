import json
import csv
import os
from datetime import datetime

OHJEET = "ohjeet.txt"
ASETUKSET = "asetukset.json"
TULOKSET = "tulokset.csv"
KENTAT = ["paivamaara", "nimi", "voittaja", "laukaukset"]


def lataa_ohjeet():
    try:
        with open(OHJEET, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Ohjeita ei löytynyt."


def lataa_asetukset():
    try:
        with open(ASETUKSET, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Tiedostoa asetukset.json ei löydy.")
        return None
    except json.JSONDecodeError:
        print("Asetustiedoston muoto on virheellinen.")
        return None


def lataa_laivat(asetukset):
    lista = []
    for tyyppi in asetukset["laivat"]:
        for _ in range(tyyppi.get("maara", 1)):
            lista.append((tyyppi["nimi"], tyyppi["pituus"]))
    return lista


def tallenna_tulos(nimi, voittaja, laukaukset):
    uusi = not os.path.exists(TULOKSET)
    with open(TULOKSET, "a", newline="", encoding="utf-8") as f:
        kirjoittaja = csv.DictWriter(f, fieldnames=KENTAT)
        if uusi:
            kirjoittaja.writeheader()
        kirjoittaja.writerow({
            "paivamaara": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "nimi": nimi,
            "voittaja": voittaja,
            "laukaukset": laukaukset,
        })


def lataa_tulokset():
    try:
        with open(TULOKSET, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


if __name__ == "__main__":
    print(lataa_ohjeet())
    asetukset = lataa_asetukset()
    if asetukset:
        print(asetukset["laudan_koko"])
        print(lataa_laivat(asetukset))
    print(lataa_tulokset())