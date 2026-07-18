import random

from assets.scripts.settings import *
from assets.scripts.classes.Enemy_Class import Enemy
from assets.scripts.classes.Player_Class import Player
from assets.scripts.classes.Collectable_Class import Items

class Game():
    def __init__(self):
        pg.init()
        pg.mixer.init()
        self.clock = pg.time.Clock()
        self.window = pg.display.set_mode((WIDTH,HEIGHT))
        pg.display.set_caption(TITLE)
        self.running = False

        self.all_sprites = pg.sprite.Group()
        self.enemy_group = pg.sprite.Group()
        self.item_group = pg.sprite.Group()

        self.player = Player(self)
        self.all_sprites.add(self.player)

        self.item = Items(self)
        self.all_sprites.add(self.item)
        self.item_group.add(self.item)
        for i in range(5):
            enemy = Enemy(self, x=random.randint(200, WIDTH - 200), y=random.randint(200, HEIGHT - 200))
            self.all_sprites.add(enemy)
            self.enemy_group.add(enemy)


    def get_input(self):
        """get all input for game"""
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False


        hits = pg.sprite.spritecollide(self.player,self.item_group,True)
        if hits:
            self.item = Items(self)
            self.all_sprites.add(self.item)
            self.item_group.add(self.item)
            enemy = Enemy(self, x=random.randint(200, WIDTH - 200), y=random.randint(200, HEIGHT - 200))
            self.all_sprites.add(enemy)
            self.enemy_group.add(enemy)


        hits = pg.sprite.spritecollide(self.player, self.enemy_group, False)
        if hits:
            self.player.kill()
            self.running = False

    def update(self):
        """updates passed in inputs"""
        self.all_sprites.update()

    def draw(self):
        self.window.fill(BLACK)
        self.all_sprites.draw(self.window)

        pg.display.flip()
    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.get_input()
            self.update()
            self.draw()

    def play(self):
        self.running=True
        self.run()