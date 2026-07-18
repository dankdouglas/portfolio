import os.path

from setuptools.command.build import build

from Assets.Scripts.settings import *

class BaseWindow(Frame):
    def __init__(self,master,game,
                color="black",
                width=640,
                height=420,
                is_full=False,
                bg_img_name=None,
                menu_bttn_img=None,
                quit_bttn_img=None,
                has_play_area=False,
                title=None):

        super().__init__(master)
        self.game = game
        self.location = os.path.dirname(__file__)
        self.assets_folder = self.location.replace("\\Scripts\\Classes","")

        #self.config(background=color)
        if is_full:
            self.w = self.master.winfo_width()
            self.h = self.master.winfo_height()
            self.config(width=master.winfo_width(), height=master.winfo_height() + 5)
        else:
            self.config(width=width,height=height+5)
            self.w = width
            self.h = height
        if bg_img_name:
            self.bg_img = os.path.join(self.assets_folder, "Sprites\\" + bg_img_name)
            raw_img = Image.open(self.bg_img)
            resize_img = raw_img.resize((self.w,self.h))
            self.bg = ImageTk.PhotoImage(resize_img)
            self.bg_lbl = Label(self,image=self.bg)
            self.bg_lbl.place(x=-2, y=0)
        if menu_bttn_img:
            # set paths to images
            self.menu_bttn_path = os.path.join(self.assets_folder, "Sprites\\"+menu_bttn_img)
            self.menu_image = Image.open(self.menu_bttn_path)
            self.menu_image = self.menu_image.resize((int(self.w*.05),int(self.w*.05)))
            self.menu_image_fixed = ImageTk.PhotoImage(self.menu_image)
            self.menu_bttn = Button(self,height= int(self.w*.08),text="menu",image=self.menu_image_fixed,command=self.open_menu,compound=TOP)
            self.menu_bttn.place(x=5,y=8)
        if quit_bttn_img:
            self.quit_bttn_path = os.path.join(self.assets_folder, "Sprites\\"+quit_bttn_img)
            # open the images fromp the ptha
            self.quit_image = Image.open(self.quit_bttn_path)
            #resize
            self.quit_image = self.quit_image.resize((int(self.w*.05),int(self.w*.05)))
            #convert
            self.quit_image_fixed = ImageTk.PhotoImage(self.quit_image)
            self.quit_bttn = Button(self,height= int(self.w*.08),text="quit",image=self.quit_image_fixed,command=self.quit_game,compound=TOP)
            self.quit_bttn.place(x=self.w-int(self.w*.05)-15,y=8)
        if has_play_area:
            if menu_bttn_img:
                self.play_area = Frame(self, background="white", width=self.w - 30, height=self.h - 120)
                self.play_area.place(x=self.w/2, y=self.h/2+self.menu_bttn.cget("height")-20,anchor=CENTER)
            elif quit_bttn_img:
                self.play_area = Frame(self, background="white", width=self.w - 20, height=self.h - 120)
                self.play_area.place(x=self.w/2, y=self.h/2+self.quit_bttn.cget("height")-20,anchor=CENTER)
            else:
                self.play_area = Frame(self, background="white", width=self.w - 20, height=self.h - 120)
                self.play_area.place(x=self.w/2, y=self.h/2,anchor=CENTER,expand=True,fill=BOTH)
        if title:
            self.title_label = Label(self,text=title,font="arial 25 bold")
            self.title_label.place(x=self.w/2,y=self.title_label.cget("height")/2+30,anchor=CENTER)
    def quit_game(self):
        answer = messagebox.askyesno("Quit?","are you want to quit?")
        if answer:
            quit()
        else:
            return
    def open_menu(self):
        print("menu open")