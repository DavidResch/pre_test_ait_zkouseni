from znamka import Znamka

prvni_znamka = Znamka("Matematika", 5, "Test", "2022-01-01", "Michal")
print(prvni_znamka)

if isinstance(prvni_znamka, Znamka):
    print("je to znamka")