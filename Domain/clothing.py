from dataclasses import dataclass



@dataclass
class Customer:
    id: int
    name: str
    type_clothes: str
    season: str 
