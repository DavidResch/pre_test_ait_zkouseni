from znamka import Znamka
from ucitel import Ucitel

from datetime import date

prvni_ucitel = Ucitel("Michal", "Horák", ["Matematika", "Fyzika"])
print(prvni_ucitel)










prvni_znamka = Znamka("Matematika", 5, "Test", date(2026, 9,11), "Michal")
print(prvni_znamka)

if isinstance(prvni_znamka, Znamka):
    print("je to znamka")