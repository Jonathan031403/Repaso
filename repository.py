from models import videoGame

class videoGameRepository:

    def __init__(self):
       self.videoGames = [
        videoGame(1, "The Witcher 3", "RPG", 30, 9.8, 2015),
        videoGame(2, "FIFA 23", "Sports", 50, 8.1, 2022),
        videoGame(3, "Minecraft", "Sandbox", 20, 9.5, 2011),
        videoGame(4, "Elden Ring", "RPG", 60, 9.7, 2022),
        videoGame(5, "Celeste", "Platformer", 15, 9.3, 2018),
        ]
       self.counter = 1

    def get_videoGame(self):
      return self.videoGames
    
    def get_videoGameById(self, videoGame_id: int):
        for videoGame in self.videoGames:
            if videoGame.id == videoGame_id:
                return videoGame
        return None
    
    def get_videoGameBygenre(self, videoGame_genre: int):
        gamesFiltrados=[]
        for videoGame in self.videoGames:
            if videoGame.genre == videoGame_genre:
                gamesFiltrados.append(videoGame)
        return gamesFiltrados
    
    def get_videGameFilterPriceMax(self, priceMAx: int):
        gamesFiltrados=[]
        for videoGame in self.videoGames:
            if videoGame.price <= priceMAx:
                gamesFiltrados.append(videoGame)
        return gamesFiltrados
    
    def get_videoGamesOrderedByPrice(self, opcion: str):
        if opcion == "asc":
             return sorted(self.videoGames, key=lambda vidoGame: vidoGame.price)
        elif opcion == "desc":
             return sorted(self.videoGames, key=lambda vidoGame: vidoGame.price, reverse=True)
        else:
            return self.videoGame
        
    def get_videoGamesOrderedByRating(self):
        return sorted(self.videoGames, key=lambda vidoGame: vidoGame.rating)
    
    def get_videoGameByName(self, videoGame_name: str):
        for videoGame in self.videoGames:
            if videoGame.name == videoGame_name:
                return videoGame
        return None