

class Ucitel:

    def __init__(self, jmeno, prijmeni, predmety):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.predmety = predmety

    def cele_jmeno(self):
        return f"{self.jmeno} {self.prijmeni}"

    def uci(self, predmet):
        return predmet in self.predmety

    def __str__(self):
        return f"{self.jmeno} {self.prijmeni} {self.predmety}"
