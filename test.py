import random

class Osoba:
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    def predstav_se(self):
        print(f"Ahoj, jmenuji se {self.jmeno} a je mi {self.vek} let.")


class Student(Osoba):
    def __init__(self, jmeno, vek, trida):
        super().__init__(jmeno, vek)
        self.trida = trida

    def studovat(self):
        prisel = random.choice([True, False])
        if prisel:
            print(f"{self.jmeno} dnes dorazil do školy a pilně studuje.")
        else:
            print(f"{self.jmeno} dnes do školy nepřišel – asi zaspal.")

class Zamestnanec(Osoba):
    def __init__(self, jmeno, vek, platova_trida):
        super().__init__(jmeno, vek)
        self.platova_trida = platova_trida

    def pracovat(self):
        print(f"{self.jmeno} pracuje podle své platové třídy {self.platova_trida}.")

class Ucitel(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, predmet):
        super().__init__(jmeno, vek, platova_trida)
        self.predmet = predmet

    def ucit(self):
        prisny = random.choice([True, False])
        if prisny:
            print(f"Učitel {self.jmeno} je dnes přísný a dává test z předmětu {self.predmet}!")
        else:
            print(f"Učitel {self.jmeno} je dnes v pohodě – žádný test nebude.")


class Sekretarka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, oddeleni):
        super().__init__(jmeno, vek, platova_trida)
        self.oddeleni = oddeleni

    def organizovat_schuzky(self):
        chaos = random.choice([True, False])
        if chaos:
            print(f"Sekretářka {self.jmeno} má dnes v oddělení {self.oddeleni} naprostý chaos v rozvrhu schůzek.")
        else:
            print(f"Sekretářka {self.jmeno} má vše perfektně zorganizováno!")


class Kuchar(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, kuchyne):
        super().__init__(jmeno, vek, platova_trida)
        self.kuchyne = kuchyne

    def pripravit_menu(self):
        kvalita = random.choice(["vynikající", "průměrné", "hrozné"])
        print(f"Kuchař {self.jmeno} dnes v kuchyni {self.kuchyne} připravil {kvalita} jídlo.")


class Uklizecka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, smena):
        super().__init__(jmeno, vek, platova_trida)
        self.smena = smena

    def naplanovat_uklid(self):
        kvalita = random.choice(["excelentní", "dobrý", "mizerný"])
        print(f"Uklízečka {self.jmeno} má {self.smena} směnu a úklid bude {kvalita}.")

def hlavni_program():
    osoby = [
        Student("Martin", 16, "2.A"),
        Ucitel("Michael", 45, "10", "Matematika"),
        Sekretarka("Daniel", 38, "8", "Ředitelna"),
        Kuchar("Robokop", 50, "6", "Školní jídelna"),
        Uklizecka("Zlatokop", 55, "5", "odpolední")
    ]

    for osoba in osoby:
        osoba.predstav_se()

        if isinstance(osoba, Student):
            osoba.studovat()
        elif isinstance(osoba, Ucitel):
            osoba.ucit()
        elif isinstance(osoba, Sekretarka):
            osoba.organizovat_schuzky()
        elif isinstance(osoba, Kuchar):
            osoba.pripravit_menu()
        elif isinstance(osoba, Uklizecka):
            osoba.naplanovat_uklid()

        print("-" * 60)

if __name__ == "__main__":
    hlavni_program()
