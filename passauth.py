import getpass

db = {"admin":"123456","super":"123456"}

user = input("Enter your username: ")
password = getpass.getpass("Enter your password: ")


for i in db.keys():
    if user == i:
        while password != db.get(i):
            password = getpass.getpass("Enter your password: ")
        break
print(f"Welcome {user}!")
