class magicalcontact:
    def __init__(self, name, email, phone_number):
        self.__name = name
        self.__email = email
        self.__phone_number = phone_number

    def get_name(self):
        return self.__name

    def get_email(self):
        return self.__email

    def get_phone_number(self):
        return self.__phone_number

    def set_email(self, email):
        self.__email = email

    def set_phone_number(self, phone_number):
        self.__phone_number = phone_number

    def describe(self):
        return f"Name: {self.__name}, Email: {self.__email}, Phone: {self.__phone_number}"

class wizardorwitch(magicalcontact):

    def __init__(self, name, email, phone_number, wand_details, house):
        super().__init__(name, email, phone_number)
        self.__house = house
        self.__wand_details = wand_details
        self.valid_houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]
        if self.__house not in self.valid_houses:
            raise ValueError(f"Invalid house! {self.__house}. Choose from {self.valid_houses}.")

    def get_house(self):
        return self.__house

    def get_wand_details(self):
        return self.__wand_details

    def describe(self):
        base_description = super().describe()
        wand_description = self.__wand_details
        return f"{base_description}, House: {self.__house}, Wand Details: {wand_description}"
class MagicalCreature(magicalcontact):
    def __init__(self, name, email, phone_number, species, is_tame):
        super().__init__(name, email, phone_number)
        self.__species = species
        self.__is_tame = is_tame

    def get_species(self):
        return self.__species

    def get_is_tame(self):
        return self.__is_tame

    def describe(self):
        base_description = super().describe()
        return f"{base_description}, Species: {self.get_species()}, Is Tame: {self.get_is_tame()}"
class magicalcontactbook:
    def __init__(self):
         self.__contacts = []

    def add_contact(self, contact):
        if isinstance(contact, magicalcontact):
            self.__contacts.append(contact)
        else:
            raise TypeError("Only magical contacts can be added.")

    def list_contacts(self):
        for contact in self.__contacts:
            print(contact.describe())

    def find_contact(self, name):
        for contact in self.__contacts:
            if contact.get_name().lower() == name.lower():
                return name + " found: " + contact.describe()
        return "Contact not found."

if __name__ == "__main__":
 book = magicalcontactbook()

# Add wizard
wand = {"length": "12 inches", "wood": "Holly", "core": "phoenix feather"}
harry = wizardorwitch("Harry Potter", "harry@hogwarts.edu", "+44 123456789", wand, "Gryffindor")
book.add_contact(harry)

dobby = MagicalCreature("Dobby", "dobby@free_elfmail.elf", "+44 987654321", "House Elf", True)
book.add_contact(dobby)

print("\nAll Contacts:")
book.list_contacts()

print("\nSearch Result:")
print(book.find_contact("Dobby"))