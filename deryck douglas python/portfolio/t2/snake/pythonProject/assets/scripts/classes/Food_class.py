import random
from assets.scripts.settings import *

class Food(object):
    def __init__(self,game):
        self.game = game
        self.x = random.randint(1,(WIDTH-TILE_SIZE)//TILE_SIZE-1)*TILE_SIZE
        self.y = random.randint(1,(HEIGHT-TILE_SIZE)//TILE_SIZE-1)*TILE_SIZE
        self.coordinates = [self.x,self.y]
        self.game.canvas.create_oval(self.x,self.y,self.x+TILE_SIZE,self.y+TILE_SIZE,fill=FOOD_COLOR,tag="Food")