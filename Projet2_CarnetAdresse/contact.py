class Contact:
    def __init__(self, name: str, email: str, phone: str):
        self.name = name
        self.email = email
        self.phone = phone

    def __str__(self):
        return f"Nom : {self.name} | Email : {self.email} | Téléphone : {self.phone}"
