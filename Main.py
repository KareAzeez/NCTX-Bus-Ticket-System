# Function to display welcome message 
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

# Function to display customer menu 
def customer_menu():
    print("CUSTOMER MENU")
    print("1. View Ticket Categories")
    print("2. Exit to Main Menu")

    while True:
        customer = input("Enter your choice:")
        if customer == "1":
            print("You've selected: Ticket Categories")
        elif customer == "2":
            print("Returning to main menu...")
            return
        else:
            print("Invalid input! Please enter 1 or 2.")

# function to display administrator menu 
def administrator_menu():
    print("ADMINISTRATOR MENU ")
    print("1. View ticket prices")
    print("2. View customers ")
    print("3. View purchases ")
    print("4. Exit to Main Menu")

    while True:
        admin = input("Enter your choice:")
        if admin == "1":
            print("You've selected: View ticket prices")
        elif admin == "2":
            print("You've selceted: View customers")
        elif admin == "3":
            print("You've selected: View purchases")
        elif admin == "4":
            print("Returning to Main Menu...")
            return
        else:
            print("Invalid input! please enter 1,2,3 or 4")

# calling the function
user_type = welcome_screen()
if user_type == "Customer":
    customer_menu()
elif user_type == "Administrator":
    administrator_menu()

#print("The user type you selected is:", user_type)
