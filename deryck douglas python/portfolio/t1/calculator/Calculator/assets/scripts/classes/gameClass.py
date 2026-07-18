import random
from tkinter.ttk import Combobox

from assets.scripts.settings import *

class Game():
    def __init__(self):
        self.root = Tk()
        self.root_setup()
        pg.mixer.init()
        self.load_sounds()
        self.make_GUI()
        self.root.mainloop()


    def load_sounds(self):
        self.bttn_click = pg.mixer.Sound("assets/sounds/fx/Blip_Select8.wav")

    def make_GUI(self):
        self.game_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=bg_color)
        self.keyboard_frame = Frame(self.game_screen, width=self.root.winfo_width(), background="red")
        self.keyboard_frame.columnconfigure(0,weight=1)
        self.keyboard_frame.columnconfigure(1,weight=8)
        self.keyboard_frame.columnconfigure(0,weight=1)

        self.game_screen.pack(expand= True,fill=BOTH)
        self.keyboard_frame.grid(row=1, column=0, sticky=NSEW)

    def root_setup(self):
            self.root.geometry(geoString)
            self.root.title(TITLE)
            # self.root.iconbitmap("assets/sprites/icons/hangman-game.ico")

