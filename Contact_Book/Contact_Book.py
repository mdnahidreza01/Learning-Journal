import json


FILE = "contacts.json"


def load_contacts():
    try:
        with open(FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_contacts(contacts):
    with open(FILE, 'w') as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact saved Successfully!")


def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for contact in contacts:
        print("-----------------------------------")
        print(f"\nName: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print("-----------------------------------")


def search_contact(contacts):
    name = input("Enter a name to search: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            print("\n---Contact Found!---")
            print(f"\nName: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            return

    print("Contact not found !!!")


def delete_contact(contacts):
    name = input("Enter a name to delete: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            print("\n--- Contact Found ---")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")

            confirm = input("Are you sure you want to delete? (y/n): ").lower()

            if confirm == "y":
                contacts.remove(contact)
                save_contacts(contacts)
                print("Contact deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Contact not found!")


def main():
    contacts = load_contacts()

    while True:
        print("\n----- Contact Book -----")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            delete_contact(contacts)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


main()
