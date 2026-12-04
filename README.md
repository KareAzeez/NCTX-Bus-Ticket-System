# BusTicketPythonProject
A user interface to the NCTX bus tickets 

Use Case 1: Welcome Screen and user type selection 

Actors:
- Customer
- Administrator

Preconditions:
- Ticket data from CSV is loaded
- User has not yet selected user type

Trigger:
- User selects one of the options:
- "Customer"
- "Administrator"
- "Exit"

Main Flow
- The program displays a welcome message to the user
- The program displays options: Customer, Administrator, Exit
- User selects usertype opion
  
Postconditions:
- if "Customer" is selected:
- Customer is shown Customer Menu options 
- if "Administrator" is selected:
- Administrator is shown admin menu options
- if "Exit" is selected
- The program ends

Alternative Flow:
- if the User selects "Exit" the program ends.


Use Case 2: Customer views available tickets 

Actors:
- Customer

Preconditions:
- Ticket data is sucessully loaded from the CSV file
- User has selected the "Customer" option from the welcome screen
- Customer can view the customer menu

Trigger:
-  Customer selects the "View Ticket Categories" option from the customer menu 

Main Flow 
- The program displays all the available ticket categories
- Customer can select preferred ticket category number
- The program proceeds to display the available top up options for selected ticket category
- Customer is able to view the available ticket category and top up options
- Customer may return to welcome screen without making any purchase 

Postconditions:
- Available ticket categories and top up options are displayed to the customer
- No purchase has been made 

Alternative Flow:
- Customer entering an invalid input prompts the program to display an error message and asks again


Use Case 3: Customer purchases a ticket 

Actors:
- Customer

Preconditions:
- The available ticket categories and topup options have been loaded from the CSV file
- The user has selected the "Customer" option on the welcome screen
- The customer has selected to "View ticket categories" from the customer menu
- The customer has selected a ticket category from the available ticket options
-  The customer has selected a topup option from the available top up options

Trigger:
- Customer selects ticket top up option to purchase
- Customer confirms if they want to purchase selected ticket

Main Flow 
- The program displays available ticket categories
- Customer selects a ticket category
- The program displays available top up options for selected ticket category
- Customer selects a top up option
- The program displays the selcted ticket details and proceeds with asking the customer to confirm purchase

Postconditions:
- Ticket purchase confimation message is displayed

Alternative Flow:
- Customer enters an Invalid input when selecting a top up option
- Customer does not confirm purchase 


Use Case 4: Saving ticket purchases 

Actors:
- Customer

Preconditions:
- Customer has selected a ticket from the ticket category 
- The customer has selected a topup option from the available top up options 
- Customer has confirmed ticket purchase

Trigger:
- Customer confirms if they want to purchase selected ticket

Main Flow 
- The program displays the selcted ticket topup title and price
- The customer confirms the purchase
- The program confirms if the purchase is successful
- The program stores the purchase in a CSV file
  
Postconditions:
- The ticket purchase is completed
- Purchase details are stored in a CSV file

Alternative Flow:
- Customer inputs "No" to purchase ticket
- Invalid input is entered when purchasing the ticket

Use Case 5: View and modify ticket prices 

Actors:
- Administrator

Preconditions:
- Ticket data from the CSV file is loaded 
- User has selected "Administrator" option from the welcome screen
- Administrator is able to view the administrator menu

Trigger:
- Administrator has selected the "change ticket prices" option from the administrator menu

Main Flow:
- The program displays the available ticket categories and their top up options alongside with prices
- Administrator is able to select a ticket category
- Administrator is able to select a top up option of the selected ticket category
- Administrator enters a new price for selected top up option
- The program updates the new price
- Confirmation message is displayed

Postconditions:
- The selected ticket price is updated

Alternative Flow:
- Administrator inputs an invalid menu option
- Administrator selects an invalid top up option or ticket category
- Administrator enters an invalid price

Use Case 6: View list of customers

Actors:
- Administator

Preconditions:
- Ticket data from the csv file has been loaded
- Purchase data from csv file has been loaded
- User has selected "Administrator" option from the welcome screen

Trigger:
- Administrator has selected "View customers" option from the administrator menu

Main Flow:
- Administrator selects "View customers" option from the administrator menu
- The program collects customer data from the purchase csv file
- The program displays a list of customers to the administrator

Postconditions:
- List of customers is displayed to the administrator

Alternative Flow:
- Administrator inputs an invalid menu option
- There is no customer data to collect from the csv file

Use Case 7: View customer purchases

Actors:
- Administrator

Preconditions:
- Ticket data from the csv file has been loaded
- Purchase data from csv file has been loaded
- User has selected "Administraor" option from the welcome screen

Trigger:
- Administrator has selected "View purchases" option from the administartor menu

Main Flow:
- Administrator selects "View purchases" option from the administrator menu
- The program displays the list of purchases from the purchase csv file
- The program displays each purchase showing its ticket details

Postconditions:
- List of ticket purchases is displayed to the administrator

Alternative Flow:
- Administrator inputs an invalid menu option
- No ticket has been purchased

<img width="1310" height="316" alt="image" src="https://github.com/user-attachments/assets/b0ca552b-01cd-43e8-8b1c-a993e326fa6f" />






