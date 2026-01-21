from address_book import AddressBook

address_book = AddressBook()

while True:
    print("\n===== Carnet d'adresse =====")
    print("1. Ajouter Contact")
    print("2. Supprimer Contact")
    print("3. Afficher Contacts")
    print("4. Quitter")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Entrer Nome: ")
        email = input("Entrer email: ")
        phone = input("Enter Numero de Telephone: ")
        address_book.add_contact(name, email, phone)

    elif choice == "2":
        name = input("Enter name to remove: ")
        address_book.remove_contact(name)

    elif choice == "3":
        address_book.display_contacts()

    elif choice == "4":
        print("Au revoir")
        break

    else:
        print("Choix invalide. Réessayez.")
