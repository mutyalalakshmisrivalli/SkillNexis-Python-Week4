# Contact Book using Dictionary

contacts = {}

def add_contact():
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()
    if name and phone:
        contacts[name] = phone
        print("Contact added successfully.")
    else:
        print("Name and phone number cannot be empty.")

def view_contacts():
    if not contacts:
        print("Contact book is empty.")
    else:
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

def search_contact():
    name = input("Enter name to search: ").strip()
    print(f"{name}: {contacts[name]}" if name in contacts else "Contact not found.")

def update_contact():
    name = input("Enter name to update: ").strip()
    if name in contacts:
        contacts[name] = input("Enter new phone number: ").strip()
        print("Contact updated.")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print("Contact deleted.")
    else:
        print("Contact not found.")

def main():
    while True:
        print("\n--- CONTACT BOOK ---")
        print("1. Add  2. View  3. Search  4. Update  5. Delete  6. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
