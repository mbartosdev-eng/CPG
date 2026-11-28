class ZapornaCastka(Exception):
    pass


class Ucet:
    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.zustatek = 0

    def __str__(self):
        return f"Na ucte {self.jmeno} je {self.zustatek}"

    def vloz(self, castka):
        if castka < 0:
            raise ZapornaCastka("Nelze vložit záporná částka")
        self.zustatek += castka

    def vyber(self, castka):
        if castka > 0 and castka <= self.zustatek:
            self.zustatek -= castka


if __name__ == "__main__":
    u1 = Ucet("Osobní")
    u1.vloz(100)
    u1.vyber(30)
    print(u1)
