from assets.scripts.settings import *

class Snake(object):
    def __init__(self,game):
        self.game = game
        self.body_length = BODY_PARTS
        self.coordinates =[]
        self.squares = []

        for i in range(self.body_length):
            self.coordinates.append([0,0])

        for x,y in self.coordinates:
            sq = self.game.canvas.create_rectangle(x,y,x+TILE_SIZE,y+TILE_SIZE,fill=SNAKE_COLOR)
            self.squares.append(sq)