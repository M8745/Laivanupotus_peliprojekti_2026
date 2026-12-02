import json
import csv
import os
import datetime

OHJEET = "ohjeet.txt"
ASETUKSET = "asetukset.json"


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
        print("Asetustiedoston muoto on virheellinen")
        return None




if __name__ == "__main__":
    print(lataa_ohjeet())
    asetukset = lataa_asetukset()
    if asetukset:
        print(asetukset["laudan_koko"])
        print(asetukset["laivat"])