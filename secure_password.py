users_password = "jayzNugget"
password = input("Enter your secret password: ")


while True:
    if users_password == password:
        print('Access granted')
        break
    else:
        print(f"Wrong password! Your password hint: It starts with {users_password[0].upper()} ands ends with {users_password[-1].upper()}")
        password = input("Enter your password again: ")