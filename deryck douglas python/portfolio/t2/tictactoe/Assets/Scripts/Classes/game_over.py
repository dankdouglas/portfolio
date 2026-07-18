from Assets.Scripts.Classes.base_window import BaseWindow
from Assets.Scripts.settings import *


class GameOverPage(BaseWindow):
    def __init__(self,master,game):
        super().__init__(master,game
                        ,is_full=True
                        ,has_play_area=False
                        ,bg_img_name="win.jpg"
                        ,quit_bttn_img="images.jpg"
                        ,title=TITLE)