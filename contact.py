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

    print("Contact added successfully.")
def view_contacts():
        if not contacts:
            print("sorry, no contacts found.")
        else:
            for name,info in contacts.items():
                print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")
            return


def search_contact():
    name = input (" enter the contact you want to search for:")

    for name,info in contacts.items():

        if name.lower() == name.lower():

            print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")

            return
def delete_contact():
    name = input("Enter the contact name to delete: ").strip()

    if name in contacts:

        del contacts[name]

        save_contacts()

        print("Contact deleted successfully.")

    else:

        print("Contact not found.")
def favorite_contact():
    name= input("Enter the contact name to mark as favorite: ").strip()
    if name not in contacts:
        print("Contact not found.")
        return
    if name in contacts:
        contacts[name]["favourite"] = True
        save_contacts()
        print("Contact marked as favorite.")
def main():
    load_contacts()

    while True:

        print('\n"WElcome to the Contact Manager"')

        print("1. Add Contact")

        print("2. View Contacts")

        print("3. Search Contact")

        print("4. Delete Contact")
        print("5. Mark Contact as Favorite")
        print("6. Exit")

        choice=input(" choose an option:")

        if choice == "1":
            add_contact()

        elif choice == "2":

            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":

            delete_contact()

        elif choice == "5":
            favorite_contact()
        elif choice == "6":
            print("Exiting the Contact Manager. Goodbye!")

            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()