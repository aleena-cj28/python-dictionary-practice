def login():
    username_correct="admin"
    password_correct="2468"

    attempt = 3

    while attempt > 0:
        username=input("Enter the Username :")
        password=input("Enter the Password :")

        if username==username_correct and password==password_correct:
            print("Login Succesfully")
            return

        else:
            attempt -= 1
            print("invalid username or password..attemt left : ",attempt)

    print("locked")

login()