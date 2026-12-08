import json
import argparse
import dns.resolver
from arsenal.comun import TIMEOUT


def adrese(domeniu):
    rez = {}

    for tip in ("A", "MX", "NS", "TXT"):
        try:
            r = dns.resolver.resolve(
                domeniu, tip, lifetime=TIMEOUT
            )
            rez[tip] = [x.to_text() for x in r]

        except Exception:
            rez[tip] = []

    return rez


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tinta")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    fisa = {
        "tinta": a.tinta,
        "dns": adrese(a.tinta)
    }

    if a.json:
        with open("arsenal/fisa.json", "w", encoding="utf-8") as f:
            json.dump(fisa, f, indent=2)

    print(fisa)


if __name__ == "__main__":
    main()