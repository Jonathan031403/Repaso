from fastapi import FastAPI, HTTPException
from repository import videoGameRepository

app = FastAPI()

repo = videoGameRepository()


@app.get("/get/Games")
def get_videoGame():
    games = repo.get_videoGame()
    return [game.to_dict() for game in games]

@app.get("/get/games/{id}")
def get_videoGameById(id: int):
    game = repo.get_videoGameById(id)
    return game.to_dict()

@app.get("/get/games/genre/{genre}")
def get_videoGameBygenre(genre: str):
    games = repo.get_videoGameBygenre(genre)
    return [game.to_dict() for game in games]

@app.get("/games/filter/price/{price}")
def get_videGameFilterPriceMax(priceMax: int):
    games = repo.get_videGameFilterPriceMax(priceMax)
    return [game.to_dict() for game in games]

@app.get("/games/ordered/price/{opcion}")
def get_videoGamesOrderedByPrice(opcion: str):
    games = repo.get_videoGamesOrderedByPrice(opcion)
    return [game.to_dict() for game in games]
    
@app.get("/games/ordered/rating")
def get_videoGamesOrderedByPrice():
    games = repo.get_videoGamesOrderedByRating()
    return [game.to_dict() for game in games]
    
@app.get("/games/search")
def get_videoGameByName(name: str):
    game = repo.get_videoGameByName(name)
    return game.to_dict()