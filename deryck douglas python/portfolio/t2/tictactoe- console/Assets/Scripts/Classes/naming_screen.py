from Assets.Scripts.Classes.base_window import BaseWindow
from Assets.Scripts.Classes.custom_message_box import CustomMesBox
from Assets.Scripts.settings import *


class NamingPage(BaseWindow):
    def __init__(self,master,game):
        super().__init__(master,game,
                        is_full=True,
                        bg_img_name="win.png",
                        )

        self.playerSelect = ttk.Combobox(self,values=["Howmany Players?"],font="ariel 20 bold")
        self.playerSelect.place(x=self.w / 2, y=85, anchor=CENTER)
        self.playerSelect.current(0)
        self.playerSelect.bind("<<ComboboxSelected>>",self.create_naming_widgits)
        self.playerSelect.config(values=["Single Player", "2 Player"])


    def create_naming_widgits(self,trash):
        players= self.playerSelect.get()
        try:
            self.p1_lbl.destroy()
            self.p1Entry.destroy()
            self.diffSelect.destroy()
            self.p2_lbl.destroy()
            self.p2Entry.destroy()
            self.start_bttn.destroy()
        except:
            pass
        if players == "Single Player":
            self.p1_lbl = Label(self,text="Player 1,s Name",font="ariel 30 bold")
            self.p1_lbl.place(x=self.w / 2, y=300, anchor=CENTER)
            self.p1Entry = Entry(self,font="ariel 30 bold")
            self.p1Entry.place(x=self.w / 2, y=400, anchor=CENTER)
            self.diffSelect = ttk.Combobox(self, values=["What Dificulty?"], font="ariel 20 bold")
            self.diffSelect.place(x=self.w / 2, y=485, anchor=CENTER)
            self.diffSelect.current(0)
            self.diffSelect.config(values=["Easy","Medium","Hard"])
        else:
            self.p1_lbl = Label(self,text="Player 1's Name",font="ariel 30 bold")
            self.p1_lbl.place(x=self.w / 2, y=300, anchor=CENTER)
            self.p1Entry = Entry(self, font="ariel 30 bold")
            self.p1Entry.place(x=self.w / 2, y=400, anchor=CENTER)
            self.p2_lbl = Label(self,text="Player 2's Name",font="ariel 30 bold")
            self.p2_lbl.place(x=self.w / 2, y=550, anchor=CENTER)
            self.p2Entry = Entry(self, font="ariel 30 bold")
            self.p1Entry.place(x=self.w / 2, y=650, anchor=CENTER)

        self.start_bttn = Button(self, text="Start Game", font="ariel 50 bold", command=self.clicked,
                                background="white", activebackground="gray")
        self.start_bttn.place(x=self.w / 2, y=self.h - 100, anchor=CENTER)

    def clicked(self):
        players = self.playerSelect.get()

        if players == "Single Player":
            p1name = self.p1Entry.get()
            p2name = ""
            if len(p1name) < 1:
                msg = CustomMesBox(self.master, title="Missing Name", text="You Must Enter A Name!!!!!",
                                options=["Ok"], icon="win.png")
                x=msg.show()
                print(x)
                return
            self.game.set_diff(self.diffSelect.get())

        else:
            p1name = self.p1Entry.get()
            p2name = self.p1Entry.get()
            if len(p1name) < 1 or len(p2name )< 1:
                msg = CustomMesBox(self.master, title="Missing Name", text="You Must Enter A Name!!!!!",
                                options=["Ok"], icon="win.png")
                x = msg.show()
                print(x)
                return

        self.game.set_p1name(p1name)
        self.game.set_p2name(p2name)
        self.game.load_game_screen()
        self.destroy()