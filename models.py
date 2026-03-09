class videoGame:

    def __init__(self, id: int, name: str, genre: str, price: int, rating: int, year: int):
        self.id = id
        self.name = name
        self.genre = genre
        self.price = price
        self.rating = rating
        self.year = year

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "genre": self.genre,
            "price": self.price,
            "rating": self.rating,
            "year": self.year
        }
    
    games = [
    {"id": 1, "name": "The Witcher 3", "genre": "RPG", "price": 30, "rating": 9.8, "year": 2015},
    {"id": 2, "name": "FIFA 23", "genre": "Sports", "price": 50, "rating": 8.1, "year": 2022},
    {"id": 3, "name": "Minecraft", "genre": "Sandbox", "price": 20, "rating": 9.5, "year": 2011},
    {"id": 4, "name": "Elden Ring", "genre": "RPG", "price": 60, "rating": 9.7, "year": 2022},
    {"id": 5, "name": "Celeste", "genre": "Platformer", "price": 15, "rating": 9.3, "year": 2018},
    ]