import csv 
from TicketClass import TicketCategory, Topup

# https://realpython.com/python-time-module/
# Calculates time ticket was purchased 
from time import time, ctime 
t = time()
ctime(t)

# Loads the data from csv file 
def load_csv():
    filename = "mobileproducts.csv"
    ticketCategory_dict = {} # dictionary to hold ticket categories 

# opens CSV file 
    with open(filename, mode="r") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            category_id= row['category_id']
            category_title= row['category_title']
            category_description= row['category_description']

            if category_id not in ticketCategory_dict:
                ticketCategory_dict[category_id] = TicketCategory(category_id, category_title, category_description)
            # creates topup object 
            topup_object = Topup(
                row['category_id'],
                row['topup_title'],
                row['topup_description'],
                row['topup_price_in_pence'],
                row['topup_passenger_class_name']
            )
            # Add topup to the category 
            ticketCategory_dict[category_id].addTopup(topup_object)

    return ticketCategory_dict
# Loads ticket categories and  topup from csv 
ticketcategories = load_csv()

# Function to display welcome message 
def welcome_screen():
    print("Welcome to NCTX Bus Ticket System")
    print("Hello, Please choose your user type below:")
    print("1. Customer ")
    print("2. Administrator")
    print("3. Exit")

    while True:
        option = input("Enter your user type:")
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
        customer = input("Enter customer menu choice:")
        if customer == "1":
            show_ticketcategories()
            #print("You've selected: Ticket Categories")
        elif customer == "2":
            return
        else:
            print("Invalid input! Please enter 1 or 2.")

# Displays all ticket categories 
def show_ticketcategories():
    print("Available Ticket Categories:")

    ticketCategory_list = list(ticketcategories.values())
    
    # displays ticket categories 
    index = 1
    for tickets in ticketCategory_list:
        print(index, tickets.getCategory_title())
        index += 1
   
    # checks customer input is a number 
    # https://www.geeksforgeeks.org/python/input-validation-in-python/
    while True:
        try:
            # Ask user to enter a ticket category 
            choice = input("Choose a ticket category number:")

            if choice == "":
                return
            choice = int(choice)
            break

        except ValueError:
            print("invalid input!Please enter a valid number.")
    # converts user input to list index 
    index = int(choice) - 1
    # Ensures selected index for ticket category exists 
    if index < 0 or index  >= len(ticketCategory_list):
        print("Invalid Category number.")
        return
    # Stores the selected ticket category 
    chosen_ticketcategory = ticketCategory_list[index]
    # displaying top ups for selected ticket category 
    show_topups(chosen_ticketcategory)

# displays ticket category topups 
def show_topups(chosen_ticketcategory):
    print("Topups for: ", chosen_ticketcategory.getCategory_title())
    topup_list = chosen_ticketcategory.getTopupTypes()

    index = 1 
    for topup in topup_list:
        price = topup.getPriceinPoundsAndPence()
        print(str(index) + "." + topup.title + "- £" + str(price))
        index += 1

    #validating user input 
    while True:
        try:
            # Ask user to enter a top up number  
            choice = input("Choose a top up  number:")

            if choice == "":
                return
            choice = int(choice)
            break

        except ValueError:
            print("invalid input!Please enter a valid number.")
            
# converts user input to list index 
    index = int(choice) - 1

    if index < 0 or index >= len(topup_list):
        print("Invalid top up number.")
        return
    
    selected_topup = topup_list[index]

    purchase_tickets(chosen_ticketcategory, selected_topup)

# fucntion to purchase tickets
def purchase_tickets(chosen_ticketcategory, selected_topup):
    print("You selected: ", selected_topup.title)
    price = selected_topup.getPriceinPoundsAndPence()
    print("Price: £",price)
    # user input to confirm purchase 
    confirmPurchase = input("Would you like to proceed to buy this ticket? (Yes/No): ")
    if confirmPurchase != "yes":
        print("Purchase cancelled")
        return 
    else:
        save_purchases(chosen_ticketcategory, selected_topup)
        print("Purchase successful!")
        print("Ticket: ", selected_topup.title, selected_topup.description)
        print("Purchsed at:", ctime(t)) # displays time ticket was purchased 
        print("Thank you for your purchase. ")

# https://www.geeksforgeeks.org/python/writing-csv-files-in-python/
def save_purchases(chosen_ticketcategory, topup):
# name of the purchase csv file 
    filename = "ticketpurchases.csv"
    # data for one purhcase to be written to the CSV file 
    purchase = [
        chosen_ticketcategory.getCategory_title(),
        topup.title,
        topup.passengerclassname,
        topup.getPriceinPoundsAndPence(),
        ctime(t)
    ]
    # Write data to the CSV file 
    with open(filename, 'a', newline = '') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(purchase)
    print("Purchase saved!")


# function to display administrator menu 
def administrator_menu():
    print("ADMINISTRATOR MENU ")
    print("1. Change ticket prices")
    print("2. View customers ")
    print("3. View purchases ")
    print("4. Exit to Main Menu")

    while True:
        admin = input("Enter admin menu choice:")
        if admin == "1":
            show_ticketprices()
        elif admin == "2":
            view_customers()
        elif admin == "3":
            view_purchases()
        elif admin == "4":
            return
        else:
            print("Invalid input! please enter 1,2,3 or 4")

# Function to show available ticket categories 
def show_ticketprices():
    print("Select a ticket category: ")
    ticketCategory_list = list(ticketcategories.values())
    
    
    # displays all ticket categories 
    index = 1
    for tickets in ticketCategory_list:
        print(index, tickets.getCategory_title())
        index += 1 
    
    # checks administrator input is a number 
    while True:
        try:
            choice = input("Choose a ticket category number:")
            if choice == "":
                return 
            choice = int(choice)
            break 
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    # converts user input to list index 
    index = int(choice) - 1 

    # Ensures selected index for ticket category exists 
    if index < 0 or index >= len(ticketCategory_list):
        print("Invalid Category number.")
        return 
    
    # stores selected ticket category 
    chosen_ticketcategory = ticketCategory_list[index]
    print("You selected:", chosen_ticketcategory.getCategory_title())

    # displaying top ups for selected ticket category 
    displaytopups_admin(chosen_ticketcategory)

# function to display top up options of elected ticket category 
def displaytopups_admin(chosen_ticketcategory):
    print("Topups for: ", chosen_ticketcategory.getCategory_title())
    topup_list = chosen_ticketcategory.getTopupTypes()

# displays the available top ups and their prices 
    index = 1
    for topup in topup_list:
        price = topup.getPriceinPoundsAndPence()
        print(str(index) + "." + topup.title + "-£" + str(price))
        index += 1
    
    while True:
        try:
            option = input("Select a top up number:")

            if option == "":
                return
            option = int(option)
            break
        except ValueError:
            print("Invalid input please enter a valid number!")
    index = int(option) - 1 

    if index < 0 or index >= len(topup_list):
        print("Invalid top up number!")
        return 
    chosen_topup = topup_list[index]
    change_ticketprices(chosen_ticketcategory, chosen_topup)

# function to change ticket prices 
def change_ticketprices(chosen_ticketcategory, chosen_topup):
    print("You selected: ", chosen_topup.title)
    # displays current price of the chosen top up option 
    price = chosen_topup.getPriceinPoundsAndPence()
    print("Current price: £", price)

# Validates new price input 
    while True:
        try:
            new_price = float(input("Enter a new price:")) # enter price in pounds 
            if new_price <= 0:
                print("Invalid price")
            else:
                break
        except ValueError:
            print("Invalid input please enter a valid price.")
    # converts pounds to pence 
    newprice_pence = int(new_price * 100)
    # updates the top up price
    chosen_topup.adminUpdatePrice(newprice_pence)

    print("Price has been updated!")
    print("New price is: £", chosen_topup.getPriceinPoundsAndPence())

def view_customers():
    customerType = []

    # https://www.geeksforgeeks.org/pandas/reading-csv-files-in-python/
    # https://stackoverflow.com/questions/3387191/python-csv-without-header
    # https://www.geeksforgeeks.org/python/why-am-i-getting-a-filenotfounderror-in-python/
    with open("ticketpurchases.csv", mode = "r") as file:
        csvFile = csv.reader(file)
        for row in csvFile:
            if len(row) >= 3:
                # passenger class column in csv file
                passengerType = row[2]
                if passengerType not in customerType:
                    customerType.append(passengerType)
    if len(customerType) == 0:
        print("No customers found.")
    else:
        print("Customers: ")
        for customer in customerType:
            print("-", customer)

def view_purchases():
        with open("ticketpurchases.csv", mode = "r") as file:
            csvFile = csv.reader(file)
            found = False 
            print("View purchased tickets below")
            print("Purchased tickets: ")
            for row in csvFile:
                if len(row) >= 5:
                    found = True
                    category = row[0]
                    topUp = row[1]
                    passengerType = row[2]
                    price = row[3]
                    time = row[4]
                
                    print("Category:", category)
                    print("topUp:", topUp)
                    print("Passenger Type:", passengerType)
                    print("Price:", price)
                    print("Time", time)
            if not found:
                print("No purchases found.")
            
# calling the function
while True:
    user_type = welcome_screen()

    if user_type == "Customer":
        customer_menu()
    elif user_type == "Administrator":
        administrator_menu()

#print("The user type you selected is:", user_type)
