import json
contacts = {}
def load_contacts():
    global contacts
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        contacts = {}
def save_contacts():
    global contacts
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)
def add_contact():
    name = input("Enter contact name: ").strip()
    if name in  contacts:
        print("Contact already exists.")
        return
    if name == "":
        print("Contact name cannot be empty.")
        return
    phone =input("Enter contact phone number: ").strip()
    email = input("Enter contact email: ").strip()
    contacts[name] = {"phone": phone, "email": email} 
    save_contacts()
    print("Contact added.")
def main():
    load_contacts()
    while True:
        print('\n"WElcome to the Contact Manager"')
        print("1. Add Contact")
        print("2. Exit")
        choice=input(" choose an option:")
        if choice == "1":
            add_contact()
        elif choice == "2":
            exit()
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()