#Create a contact book where users can store, search, update, and delete contacts. Use dictionary for storing contacts.
contact = {}
def add():
    name = input("name: ")
    phone = input("phonenumber: ")
    contact[name] = phone

def search():
    name = input("search name: ")
    if name in contact:
        print("Phone number:", contact[name])
    else:
        print("not found")

def update():
    name = input("name update: ")
    if name in contact:
        phone = input("new phonenumber: ")
        contact[name] = phone
    else:
        print("not found")

def delete():
    name = input("name to delete: ")
    if name in contact:
        del contact[name]
        print("Contact deleted")
    else:
        print("not found")

def view():
    print("Contact List:")
    for name, phone in contact.items():
        print(name, ":", phone)
    
while True:
    print("1. Add")
    print("2. Search")
    print("3. Update")
    print("4. Delete")
    print("5. View All ")
    print("6. Exit")

    choice = int(input())

    if choice == 1:
        add()
    elif choice == 2:
        search()
    elif choice == 3:
        update()
    elif choice == 4:
        delete()
    elif choice == 5:
        view()
    elif choice == 6:
        break
    else:
        print("Invalid number")