from allat import Állatfaj

def main():
    allatok = []
    for i in range(1, 4):
        nev = input(f"{i}. állatfaj neve: ").strip()
        if not nev:
            nev = input(f"{i}. állatfaj neve (üres volt, adja meg újra): ").strip()
        while True:
            try:
                tomeg = float(input(f"{i}. állatfaj tömege: ").strip())
                break
            except ValueError:
                print("Érvénytelen tömeg, próbálja újra.")

        allatok.append(Állatfaj(nev, tomeg))

    legnehezebb = max(allatok, key=lambda allat: allat.tömeg)

    with open("legnehezebb.txt", "w", encoding="utf-8") as faj_file:
        faj_file.write(legnehezebb.fajnév)

if __name__ == "__main__":
    main()
