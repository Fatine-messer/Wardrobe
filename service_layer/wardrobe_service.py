from data_layer.clothing_repository import ClothingRepository

class Wardrobe:
    
    def __init__(self, db_path):
        self.repository = ClothingRepository(db_path)
        
    def list_clothes(self):
        return self.repository.list_clothes()
    
    
    
    
    
    
    
    