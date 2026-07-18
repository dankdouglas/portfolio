from assets.scripts.settings import *


class Player(pg.sprite.Sprite):
    def __init__(self, game, x=0, y=0):
        self.game = game
        super().__init__()
        self.image = pg.Surface((25, 25))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = (x, y)


    def update(self):
        self.rect.center = pg.mouse.get_pos()