from datetime import date
class Znamka:

    def __init__(self, predmet, hodnota, popis, datum, ucitel, vaha=1):
        if not isinstance(datum, date):
            raise TypeError("datum musi byt typu date")
        self.predmet = predmet
        self.hodnota = hodnota
        self.popis = popis
        self.datum = datum
        print(type(self.datum))
        self.ucitel = ucitel
        self.vaha = vaha

    def __str__(self):
        return f"{self.predmet} {self.hodnota} {self.popis} {self.datum} {self.ucitel} {self.vaha}"


