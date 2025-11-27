class TicketCategory:
    def __init__(self, category_id, category_title, category_description):
        self.category_id = category_id
        self.category_title = category_title
        self.category_description = category_description
        self.topupTypes = [] #creates an empty list inside each ticketcategory object 
    def getCategory_id(self):
        return self.category_id 
    def getCategory_title(self):
        return self.category_title
    def addTopup(self, topup):
        self.topupTypes.append(topup)
    def getTopupTypes(self):
        return self.topupTypes
    def findTopUpTypeByName(self, topupName):
        for topupType in self.topupTypes:
            if topupName in topupType.category_title:
                return topupType
        return None
    
    class Topup:
        def __init__(self, categoryid, title, description, priceinpence,passenegerclassname):
            self.categoryid = categoryid
            self.title = title 
            self.description = description
            self.priceinpence = priceinpence 
            self.passengerclassname = passenegerclassname
        def getPriceinPoundsAndPence(self):
            priceinPounds = self.priceinpence / 100
            return priceinPounds
        def adminUpdatePrice(self, price):
            pass