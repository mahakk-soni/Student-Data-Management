login=0
correct_username = "Mahak@07"
correct_password = "Mahak@xyz"


while True:
    username = input("Enter username: ")
    if username == correct_username:
        break
    else:
        print("Incorrect username. Try again.\n")

attempts = 3
for i in range(attempts):
    password = input("Enter password: ")
    if password == correct_password:
        print("Login successful!\n")
        login=1
        break
    else:
        print("Incorrect password.\n")
        
    if i == attempts - 1:
        print("Too many failed attempts. Exiting.")
        exit()