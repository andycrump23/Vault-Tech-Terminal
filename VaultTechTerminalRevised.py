print("=== VAULT-TEC TERMINAL ===")

attempts = 3

while attempts >0:

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == "andy" and password == "password":
        print("Admin Access Granted")
        print("Loading Vault Systems..")
        break
    elif username == "guest" and password == "password":
        print("Guest Access Granted")
        print("Limited Permissions Granted")
        break 

    else:
        attempts -=1
        print ("Access Denied")
        print ("Attempts Remaining:", attempts)
        if attempts == 1:
            print ("Warning, One Attempts Remaining.")
if attempts == 0:
    print("Terminal Locked")
