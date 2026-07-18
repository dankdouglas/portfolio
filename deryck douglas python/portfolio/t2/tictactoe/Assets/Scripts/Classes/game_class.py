import os.path

from Assets.Scripts.Classes.base_window import BaseWindow
from Assets.Scripts.Classes.naming_screen import NamingPage
from Assets.Scripts.Classes.game_screen import GamePage
from Assets.Scripts.Classes.game_over import GameOverPage
from Assets.Scripts.Classes.high_score import HighScorePage
from Assets.Scripts.Classes.title_screen import TitlePage
from  Assets.Scripts.settings import *

class Game():
    def __init__(self):
        # constructor method
        self._p1name=""
        self._p2name=""
        self.diff = None
        pg.mixer.init()
        self.root = Tk()
        self.get_file_locations()
        self.load_imgs()
        self.root_setup()
        self.load_snds()
        pg.mixer.music.play(loops=-1)
        pg.mixer.music.set_volume(0.5)
        self.setupGame()

    def play(self):
        # starts the main Game playing
        self.root.mainloop()

    def root_setup(self):
        # sets up the main root window
        self.root.geometry(geo_string)
        self.root.title(TITLE)
        self.root.iconbitmap(self.icon)
        self.root.resizable(0, 0)

    def get_file_locations(self):
        self.file_location = os.path.dirname(__file__)
        self.file_location = self.file_location.replace("\\Assets\\Scripts\\Classes", "")
        self.assets_folder = os.path.join(self.file_location, "Assets")
        self.scripts_folder = os.path.join(self.assets_folder, "Scripts")
        self.sounds_folder = os.path.join(self.assets_folder, "SFX")
        self.sprites_folder = os.path.join(self.assets_folder, "Sprites")


    def load_imgs(self):
        # loads in images
        self.icon = os.path.join(self.sprites_folder,"ttticon.ico")
        self.main_bg = os.path.join(self.sprites_folder,"win.png")
        self.menu_bttn = os.path.join(self.sprites_folder, "settings_button.png")

    def load_snds(self):
        # load in music
        pg.mixer.music.load(os.path.join(self.sounds_folder,"Wallpaper.mp3"))

    def setupGame(self):
        self.window = TitlePage(self.root,self)
        self.window.pack()

    def load_naming_screen(self):
        self.window = NamingPage(self.root,self)
        self.window.pack()

    def load_game_screen(self):
        self.window = GamePage(self.root,self)
        self.window.pack()
        print(self._p1name,self._p2name,self.diff)

    def load_gameOver_screen(self,w,l,t):
        self.window = GameOverPage(self.root,self,w,l,t)
        self.window.pack()

    def load_highScore_screen(self):
        self.window = HighScorePage(self.root,self)
        self.window.pack()


    def set_p1name(self,name):
        self._p1name = name

    def set_p2name(self,name):
        self._p2name = name

    def set_diff(self,value):
        if value in ("Easy","Medium","Hard"):
            self.diff=value
        else:
            self.diff = "imp"

    def get_p1name(self):
        return self._p1name

    def get_p2name(self):
        return self._p2name