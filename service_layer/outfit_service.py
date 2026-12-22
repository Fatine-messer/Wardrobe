from data_layer.outfit_repository import OutfitRepository

class OutfitService:
    def __init__(self, db_path):
        self.repository = OutfitRepository(db_path)
    
    def add_outfit(self, outfit):
        return self.repository.add_outfit(outfit)
    
    def search_outfit(self, keyword):
        return self.repository.search_outfit(keyword)
    
    def list_outfits(self):
        return self.repository.list_outfits()
    
    def delete_outfit(self, outfit_id):
        return self.repository.delete_outfit(outfit_id)
    
    def update_outfit(self, outfit_id, name=None, occasion=None):
        return self.repository.update_outfit(outfit_id, name, occasion)
    
    def random_outfit(self):
        return self.repository.random_outfit()