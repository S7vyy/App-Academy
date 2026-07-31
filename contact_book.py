contact_list = []


def add_contact():
    add = {
        "name" : input("Enter contacts name: "),
        "phone" : int(input("Enter contacts 10 digits number: ")[:10]),
        "email" : input("Enter your email(without the @gmail.com): ")
    }
    
    contact_list.append(add)

def search_contact(name):
    for contacts in contact_list:
        if name in contacts.get("name"):
            print(f'Name: {contacts['name']}')
            print(f'Phone number: {contacts['phone']}')
            print(f'Email: {'email'}@gmail.com')

def delete_contact(name):
    for contacts in contact_list:
        if name in contacts.get("name"):
            del contacts

def view_all():
    for contacts in contact_list:
        print(f"Name: {contacts.get("name")}")
        print(f"Phone number: {contacts.get("phone")}")
        print(f"Email: {contacts.get("email")}@gmail.com\n")
    

while True:
    print("1: Add \n2: Search \n3: Delete \n4: View \n5: Exit")
    select = int(input(f"Select an number: "))
    
    if select == 1:
        add_contact()
    elif select == 2:
        name = input('Enter contacts name: ')
        print(search_contact(name))
    elif select == 3:
        name = input('Enter contacts name: ')
        print(delete_contact(name))
    elif select == 4:
        view_all()
        break
    elif select == 5:
        break

print(f"")