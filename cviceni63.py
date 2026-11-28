import json


class Osoba:
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek


if __name__ == "__main__":
    with open("osoby.json", "r", encoding="utf-8") as soubor:
        data = json.load(soubor)

    osoby = [Osoba(osoba["jmeno"], osoba["vek"]) for osoba in data]

    print("Původní osoby:")
    for osoba in osoby:
        print(f"{osoba.jmeno}, {osoba.vek}")

    pocet = int(input("Zadej počet osob: "))

    for cislo in range(1, pocet + 1):
        jmeno = input(f"Zadej jméno osoby {cislo}: ")
        vek = int(input(f"Zadej věk osoby {cislo}: "))
        osoby.append(Osoba(jmeno, vek))

    data = [{"jmeno": osoba.jmeno, "vek": osoba.vek} for osoba in osoby]

    with open("osoby.json", "w", encoding="utf-8") as soubor:
        json.dump(data, soubor, ensure_ascii=False, indent=4)

    print("Výsledek (původní i nově přidané osoby):")
    for cislo, osoba in enumerate(osoby, start=1):
        print(f"{cislo}. {osoba.jmeno}, {osoba.vek}")