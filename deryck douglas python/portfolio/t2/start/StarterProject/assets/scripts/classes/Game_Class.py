from assets.scripts.settings import *

class Game():
    def __init__(self):
        pg.init()
        pg.mixer.init()
        self.clock = pg.time.Clock()
        self.window = pg.display.set_mode((WIDTH,HEIGHT))
        pg.display.set_caption(TITLE)
        self.running = False

    def get_input(self):
        """get all input for game"""
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False


    def update(self):
        """updates passed in inputs"""
        pass
    def draw(self):
        self.window.fill(BLACK)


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