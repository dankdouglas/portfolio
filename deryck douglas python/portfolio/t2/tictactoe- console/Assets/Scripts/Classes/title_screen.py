from Assets.Scripts.Classes.base_window import BaseWindow
from Assets.Scripts.settings import *


class TitlePage(BaseWindow):
    def __init__(self,master,game):
        super().__init__(master,game
                        ,is_full=True
                        ,has_play_area=False
                        ,bg_img_name="win.jpg"
                        ,quit_bttn_img="images.jpg"
                        ,title=TITLE)

        self.start_bttn = Button(self,text="Start Game",font="arial 50 bold",command=self.clicked)
        self.start_bttn.place(x=self.w/2,y=self.h/2-100,anchor=CENTER)
        self.title_label.config(font="ariel 50 bold")

    def clicked(self):
        self.destroy()
        self.game.load_naming_screen()
