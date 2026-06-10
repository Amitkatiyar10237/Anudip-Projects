import os

# Node Class
class Node:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.next = None


# Contact Book Class
class ContactBook:

    def __init__(self):
        self.head = None

    # Magic Function: Display Contacts
    def __str__(self):
        if self.head is None:
            return "No Contacts Found!"

        result = "\nContact List\n"
        temp = self.head

        while temp:
            result += f"Name: {temp.name}, Phone: {temp.phone}\n"
            temp = temp.next

        return result

    # Magic Function: Count Contacts
    def __len__(self):
        count = 0
        temp = self.head

        while temp:
            count += 1
            temp = temp.next

        return count

    # Add Contact
    def add_contact(self, name, phone):

        if not phone.isdigit():
            print("Phone number must contain only digits!")
            return

        new_node = Node(name, phone)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

        print("Contact Added!")

    # Search Contact
    def search_contact(self, name):
        temp = self.head

        while temp:
            if temp.name.lower() == name.lower():
                print(f"Found -> {temp.name}: {temp.phone}")
                return
            temp = temp.next

        print("Contact Not Found!")

    # Delete Contact
    def delete_contact(self, name):
        temp = self.head
        prev = None

        while temp:
            if temp.name.lower() == name.lower():

                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Contact Deleted!")
                return

            prev = temp
            temp = temp.next

        print("Contact Not Found!")

    # Save Contacts
    def save_contacts(self):
        with open("contacts.txt", "w") as file:

            temp = self.head

            while temp:
                file.write(temp.name + "," + temp.phone + "\n")
                temp = temp.next

        print("Contacts Saved!")

    # Load Contacts
    def load_contacts(self):
        if not os.path.exists("contacts.txt"):
            return

        with open("contacts.txt", "r") as file:

            for line in file:
                name, phone = line.strip().split(",")
                self.add_contact(name, phone)


# Main Program
book = ContactBook()

book.load_contacts()

while True:

    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Display Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Total Contacts")
    print("6. Save Contacts")
    print("7. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        book.add_contact(name, phone)

    elif choice == "2":
        print(book)      # __str__()

    elif choice == "3":
        name = input("Enter Name to Search: ")
        book.search_contact(name)

    elif choice == "4":
        name = input("Enter Name to Delete: ")
        book.delete_contact(name)

    elif choice == "5":
        print("Total Contacts =", len(book))   # __len__()

    elif choice == "6":
        book.save_contacts()

    elif choice == "7":
        book.save_contacts()
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")