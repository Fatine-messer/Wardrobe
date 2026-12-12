from dataclasses import dataclass



@dataclass
class Clothes:
    id: int
    name: str
    type_clothes: str
    season: str 
    washed: bool 
    
