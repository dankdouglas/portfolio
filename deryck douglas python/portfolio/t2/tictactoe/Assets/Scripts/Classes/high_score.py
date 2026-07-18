from Assets.Scripts.Classes.base_window import BaseWindow
from Assets.Scripts.settings import *


class HighScorePage(BaseWindow):
    def __init__(self,master,game):
        super().__init__(master,game
                        ,is_full=True
                        ,has_play_area=False
                        ,bg_img_name="win.jpg"
                        ,quit_bttn_img="images.jpg"
                        ,title=TITLE)

        self.wall_of_shame = Text(self, background="light green", font="arial 22", width=45, height=20)
        self.vScroll = Scrollbar(self.wall_of_shame, orient="vertical")
        self.hScroll = Scrollbar(self.wall_of_shame, orient="horizontal")

        self.vScroll.pack(side=RIGHT, fill="y")
        self.hScroll.pack(side=BOTTOM, fill="y")

        self.wall_of_shame.place(x=self.w // 2, y=self.h // 2 - 50, anchor=CENTER)

        self.wall_of_shame.config(yscrollcommand=self.vScroll.set,xscrollcommand=self.hScroll.set)
        self.wall_of_shame.pack()

        for i in range(1000):
            self.wall_of_shame.insert(END, "Name "+str(i)+"Wins=3, Loses=2 Ties=999\n")
        self.wall_of_shame.config(state="disabled")

        self.start_bttn = Button(self, Text="Back to title", font="ariel 50 bold", command="self.clicked",
                                background="white", activebackground="gray")
        self.start_bttn.place(x=(self.w / 2), y=self.h - 100, anchor=CENTER)

    def clicked(self):
        self.destroy
        self.game.setup_game()
