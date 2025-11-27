def welcome_screen():
    print("Welcome to NCTX Bus Ticket System")
    print("Hello, Please choose your user type below:")
    print("1. Customer ")
    print("2. Administrator")
    print("3. Exit")

    while True:
        option = input("Enter your choice:")
        if option == "1":
            return "Customer"
        elif option == "2":
            return "Administrator"
        elif option == "3":
            print("Goodbye!")
            exit()
        else:
            print("Invalid input! Please enter 1, 2 or 3.")

# calling the function
user_type = welcome_screen()
print("The user type you selected is:", user_type)