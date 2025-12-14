# BusTicketPythonProject
A user interface to the NCTX bus tickets 

Use Case 1: Welcome Screen, user selects usertype and views tickets 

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
Postconditions:
- if "Customer" is selected:
- Customer is shown Customer Menu
- Customer is able to view all available ticket categories and topup options. 
- if "Administrator" is selected:
- Administrator is shown admin menu options
- if "Exit" is selected
- The program ends

Alternative Flow:
- if user selects the "Administrator" option the admin menu options are displayed
- if the User selects "Exit" the program ends.


Use Case 2: Customer purchases a ticket 

Actors:
- Customer

Preconditions:
- The available ticket categories and topup options have been loaded from the CSV file
- The user has already selected the "Customer" option on the welcome screen
- The customer has already selected to "View ticket categories" from the customer menu
- The customer has selected a ticket category from the available ticket options

Trigger:
- Customer selects ticket top up option to purchase 

Main Flow 
PostConditions:
- Ticket purchase is created
- The purchase is stored in a csv file
- Ticket purchase confimation message is displayed 

Alternative Flow:
- Customer enters an Invalid input when selecting a top up option
- Customer does not confirm purchase 

