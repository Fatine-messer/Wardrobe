from data_layer.clothing_repository import ClothingRepository

class Wardrobe:
    
    def __init__(self, db_path):
        self.repository = ClothingRepository(db_path)
        
    def list_clothes(self):
        return self.repository.list_clothes()
    
    def add_clothes(self, clothes):
        return self.repository.add_clothes(clothes)
    
    def search_clothes(self, keyword):
        return self.repository.search_clothes(keyword)
    
    def delete_clothes(self, clothes_id):
        return self.repository.delete_clothes(clothes_id)
    
    def update_clothes(self, clothes_id, name=None, type_clothes=None, season=None, washed=None):
        return self.repository.update_clothes(clothes_id, name, type_clothes, season, washed)
    
    def wash_clothes(self, clothes_id):
        return self.repository.wash_clothes(clothes_id)
    
    def washed_clothes(self):
        return self.repository.washed_clothes()
    
    def dirty_clothes(self):
        return self.repository.dirty_clothes()
    
    
    
    
    
    