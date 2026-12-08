import os
import hashlib
import argparse

MAGIC = {
    b"\x89PNG": "PNG",
    b"%PDF": "PDF",
    b"PK\x03\x04": "ZIP",
    b"GIF8": "GIF"
}


def tip(head):
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"


def amprenta_fisier(cale):
    with open(cale, "rb") as f:
        date = f.read()

    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16]
    }


def scaneaza(folder):
    rez = []

    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)

        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))

    return rez


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    a = p.parse_args()

    for r in scaneaza(a.folder):
        print(f"{r['nume']:14} {r['tip']:11} {r['sha256']}")


if __name__ == "__main__":
    main()