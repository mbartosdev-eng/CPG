JEDNOTKY = ["nula", "jedna", "dva", "tři", "čtyři", "pět", "šest", "sedm", "osm", "devět"]
NACTI = ["jedenáct", "dvanáct", "třináct", "čtrnáct", "patnáct",
         "šestnáct", "sedmnáct", "osmnáct", "devatenáct"]
DESITKY = ["", "deset", "dvacet", "třicet", "čtyřicet", "padesát",
           "šedesát", "sedmdesát", "osmdesát", "devadesát"]


def cislo_text(cislo):
    # funkce zkonvertuje cislo do jeho textove reprezentace
    # napr: "25" -> "dvacet pět", omezte se na cisla od 0 do 100
    cislo = int(cislo)  # input() vrací text, musíme ho převést na číslo

    if cislo < 0 or cislo > 100:
        return "číslo mimo rozsah 0 až 100"
    if cislo == 100:
        return "sto"
    if cislo < 10:
        return JEDNOTKY[cislo]
    if cislo == 10:
        return DESITKY[1]
    if cislo < 20:
        return NACTI[cislo - 11]  # 11 -> index 0

    desitky = cislo // 10
    jednotky = cislo % 10
    if jednotky == 0:
        return DESITKY[desitky]
    return f"{DESITKY[desitky]} {JEDNOTKY[jednotky]}"


if __name__ == "__main__":
    cislo = input("Zadej číslo: ")
    text = cislo_text(cislo)
    print(text)
