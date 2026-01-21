import random

def demander_entier_entre_1_et_100(tentative: int) -> int:

    while True:
        saisie = input(f"(Tentative:{tentative}) - c'est quoi votre nombre? ")


        try:
            n = int(saisie)
        except ValueError:
            print("Vous devez inserer un nombre entier!")
            continue


        if n < 1 or n > 100:
            print("Vous devez inserer un nombre entre 1 et 100")
            continue

        return n


def jouer_une_partie() -> None:
    nombre_mystere = random.randint(1, 100)
    tentatives = 0

    print("------------------------")
    print("   Nombre mystère")
    print("------------------------")

    while True:
        tentatives += 1
        proposition = demander_entier_entre_1_et_100(tentatives)

        if proposition < nombre_mystere:
            print("Non, c'est plus grand")
        elif proposition > nombre_mystere:
            print("Non, c'est plus petit")
        else:
            print(f"Bravo, vous avez trouvé le nombre mystère {nombre_mystere}.")
            print(f"Nombre de tentative(s) : {tentatives}")
            break


def demander_rejouer() -> bool:
    while True:
        rep = input("Voulez-vous rejouer ? (o/n) ").strip().lower()
        if rep in ("o", "oui"):
            return True
        if rep in ("n", "non"):
            return False
        print("Réponse invalide. Tapez 'o' pour oui ou 'n' pour non.")


def main():
    while True:
        jouer_une_partie()
        if not demander_rejouer():
            print("Bsslama!")
            break


if __name__ == "__main__":
    main()
