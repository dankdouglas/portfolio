from assets.scripts.settings import *
class Items(pg.sprite.Sprite):
    def __init__(self, game, x=WIDTH / 2, y=HEIGHT / 2):
        self.game = game
        super().__init__()
        self.image = pg.Surface((50, 50))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.x = random.randint(0,WIDTH-50)
        self.y = random.randint(0,HEIGHT-50)
        self.rect.x = self.x
        self.rect.y = self.y


    def update(self):
        pass