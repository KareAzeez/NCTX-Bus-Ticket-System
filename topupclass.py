import csv 
from TicketClass import TicketCategory, Topup

# Creates a topup 
mytopup = Topup("5209d259-0bd8-451d-93f3-d11c9366d98b", 
                "Academic Year tickets for school-college and university students", 
                "NTU Academic Year 2025/6", 
                29900, 
                "student"
                )

print(mytopup.title)
print(mytopup.getPriceinPoundsAndPence())

my2ndTopUp = Topup("1e41e45d-43dc-4005-afe1-d0cccf2c4be1", 
                   "Single journeys on NCT buses in the City Zone", 
                   " Under 19 Single 10 trips", 
                   300, 
                   "Under 19"
                   )

print(my2ndTopUp.title)
print(my2ndTopUp.getPriceinPoundsAndPence())
filepath = "mobileproducts.csv"
categoryList = []
categoryObjectList = []

# Loads the csv 
with open(filepath, mode = 'r') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    for line in csv_reader:
        if line["category_title"] not in categoryList:
            categoryList.append(line["category_title"])
            thisCategory = TicketCategory(line["category_id"],line["category_title"], line["category_description"]  )
            categoryObjectList.append(thisCategory)

for data in categoryObjectList:
    print(data.getCategory_id()+ " " + data.getCategory_title()) 
