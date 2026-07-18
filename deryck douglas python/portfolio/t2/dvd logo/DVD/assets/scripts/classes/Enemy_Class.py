import random

from assets.scripts.settings import *

class Enemy(pg.sprite.Sprite):
    def __init__(self,game,x=WIDTH/2,y=HEIGHT/2):
        self.game=game
        super().__init__()
        self.image = pg.Surface((50,50))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = (x,y)
        self.speed_x = random.randint(-20,20)
        self.speed_y = random.randint(-20,20)
        if self.speed_x == 0 or self.speed_y ==0:
            self.speed_x = random.randint(-20, 20)
            self.speed_y = random.randint(-20, 20)

        self.wrap = False
        self.bounce = True


    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.wrap:
            if self.rect.right < 0:
                self.rect.left = WIDTH
            elif self.rect.left > WIDTH:
                self.rect.right = 0
            elif self.rect.bottom < 0:
                self.rect.top = 0
            elif self.rect.top > HEIGHT:
                self.rect.bottom = 0
        elif self.bounce:
            if self.rect.bottom >= HEIGHT or self.rect.top <= 0:
                self.speed_y *= -1
            elif self.rect.right >= WIDTH or self.rect.left <= 0:
                self.speed_x *= -1