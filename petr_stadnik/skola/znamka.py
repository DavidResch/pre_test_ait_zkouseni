from datetime import date
class Znamka:

    def __init__(self, predmet, hodnota, popis, datum, ucitel, vaha=1):
        self.predmet = predmet
        self.hodnota = hodnota
        self.popis = popis
        dd, mm, yy = list(map(int, datum.split('-')))
        self.datum = date(dd, mm, yy)
        print(type(self.datum))
        self.ucitel = ucitel
        self.vaha = vaha

    def __str__(self):
        return f"{self.predmet} {self.hodnota} {self.popis} {self.datum} {self.ucitel} {self.vaha}"


