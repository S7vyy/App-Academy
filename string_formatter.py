name = input("Please enter your first name: ").title()
last_name = input("Also enter your last name: ").title()
bio_message = input("What is your message to the world\\or how you describe yourself: ").strip().replace("I am", "I'm")
username = f'{name[0]}{last_name}'


print(f'My name is: {name} {last_name} \nMy message to you all is: {bio_message}')
print(len(bio_message))
print(f'Username: {username.lower()}')