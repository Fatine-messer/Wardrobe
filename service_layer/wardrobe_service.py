
class Wardrobe:
    
    def __init__(self, clothes):
        self.database = []
        self.clothes = clothes
    
    def addClothes(self, clothes):
        if clothes.lower() in self.database:
            print("It already exists.")
        else:
            self.database.append(clothes.lower())
            
            
    
    def searchClothes(self):
        pass
    
    def deleteClothes(self):
        pass
    
    def updateClothes(self):
        pass
    
    def listClothes(self):
        pass
    

    
    