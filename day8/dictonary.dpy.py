#TODO:  Contact Book Project

# Step 0: Create an empty contact book
contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone

    print(f"{name} added successfully.\n")

def view_contact():
    name = input("Enter name to view: ")
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name} not found.\n")

def update_contact():
    name = input("Enter name to update: ")
    if name in contacts:
        new_number = input("Enter new phone number: ")
        contacts[name] = new_number
        print(f"{name} updated successfully.\n")
    else:
        print(f"{name} not found.\n")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"{name} deleted successfully.\n")
    else:
        print(f"{name} not found.\n")

def show_all_contacts():
    if not contacts:
        print("Contact book is empty.\n")
    else:
        print("\nContact Book:")
        for name, number in contacts.items():
            print(f"{name}: {number}")
        print()

# Step 3: Main loop
while True:
    print("=== Contact Book ===")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Show All Contacts")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        show_all_contacts()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")
