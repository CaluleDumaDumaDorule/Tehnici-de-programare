import argparse
import json
import os
from dataclasses import asdict

from arsenal.unelte.amprenta import Amprenta
from arsenal.unelte.codare import Codare
from arsenal.unelte.lungime import Lungime

from arsenal.privesc.enum import enumereaza
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip
from arsenal.aparare.detector import suspecti
from arsenal.windows.inventar import Inventar
from arsenal.forensics.amprente import scaneaza


def ruleaza_tot(tinta):
    unelte = [Amprenta(tinta), Codare(tinta), Lungime(tinta)]
    raport = {}

    for u in unelte:
        try:
            raport[u.nume] = u.ruleaza()
        except Exception as e:
            raport[u.nume] = f"eroare: {e}"

    return raport


def ruleaza_misiune(d):
    raport = {}

    try:
        raport["privesc"] = enumereaza(d)
    except Exception as e:
        raport["privesc"] = f"eroare: {e}"

    try:
        raport["aparare"] = suspecti(
            pe_ip(citeste_esecuri(os.path.join(d, "auth.log")))
        )
    except Exception as e:
        raport["aparare"] = f"eroare: {e}"

    try:
        inventar = Inventar.din_json(
            os.path.join(d, "procese.json")
        )
        raport["windows"] = [
            asdict(p) for p in inventar.suspecte()
        ]
    except Exception as e:
        raport["windows"] = f"eroare: {e}"

    try:
        raport["forensics"] = scaneaza(
            os.path.join(d, "probe")
        )
    except Exception as e:
        raport["forensics"] = f"eroare: {e}"

    return raport


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tinta")
    a = p.parse_args()

    if os.path.isdir(a.tinta):
        raport = ruleaza_misiune(a.tinta)

        with open("raport_misiune.json", "w", encoding="utf-8") as f:
            json.dump(raport, f, indent=2)

        print("Raport salvat in raport_misiune.json")

    else:
        raport = ruleaza_tot(a.tinta)

        for nume, rezultat in raport.items():
            print(f"{nume}: {rezultat}")


if __name__ == "__main__":
    main()