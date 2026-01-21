from contact import Contact


class AddressBook:
    def __init__(self, filename="contacts.txt"):
        self.contacts = []
        self.filename = filename
        self.load_contacts()

    def load_contacts(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                for line in f:
                    name, email, phone = line.strip().split(";")
                    self.contacts.append(Contact(name, email, phone))
        except FileNotFoundError:
            pass

    def save_contacts(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            for contact in self.contacts:
                f.write(f"{contact.name};{contact.email};{contact.phone}\n")

    def add_contact(self, name, email, phone):
        self.contacts.append(Contact(name, email, phone))
        self.save_contacts()
        print("Contact ajouté avec succès.")

    def remove_contact(self, name):
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                self.contacts.remove(contact)
                print("Contact supprimé.")
                return
        print("Contact introuvable.")

    def display_contacts(self):
        if not self.contacts:
            print("Aucun contact dans le carnet.")
            return

        print("\n--- Liste des contacts ---")
        for contact in self.contacts:
            print(contact)
