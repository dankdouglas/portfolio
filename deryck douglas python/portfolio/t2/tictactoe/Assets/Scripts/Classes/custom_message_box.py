import pygame as pg
from tkinter import *
import random
from tkinter import font
from tkinter import messagebox
import os
from PIL import ImageTk,Image
from tkinter import  Toplevel, Label

class CustomMesBox(object):
    def __init__(self,master,width=400,height=200,title="custom box",text="type text here",options=["Yes","No"],icon=None):
        self.location = os.path.dirname(__file__)
        self.assets_folder = self.location.replace("\\Scripts\\Classes", "")
        self.parent = master
        self.result = None
        self.top = Toplevel(master)
        self.text = text
        self.options = options
        self.icon = icon
        self.width = max(width,len(options) * 100)
        self.height = height


        self.top.title(title)
        self.top.transient(master)
        self.center_window()
        self.setup_ui()
    def center_window(self):
        sw = self.top.winfo_screenwidth()
        sh = self.top.winfo_screenheight()
        x = (sw -self.width)//2
        y= (sh-self.height)//2
        self.top.geometry(f"{self.width}x{self.height}+{x}+{y}")
    def setup_ui(self):
        self.f0 = Frame(self.top)
        if self.icon:
            try:
                self.icon = os.path.join(self.assets_folder,"Sprites\\" + self.icon)
                img = Image.open(self.icon)
                img = img.resize((50,50))
                self.img = ImageTk.PhotoImage(img)
                icon_label = Label(self.f0, image=self.img)
                icon_label.pack(side=LEFT,padx=10)
            except:
                pass
        self.top.l1 = Label(self.f0,text=self.text,wraplength=self.width-80,justify=LEFT)
        self.top.l1.pack(side=LEFT,pady=30)
        self.f0.pack()
        self.top.f1 = Frame(self.top)
        for i,option in enumerate(self.options):
            bttn = Button(self.top.f1,text=option,width=15,command=lambda id=1:self.return_option(id) )
            bttn.pack(side=LEFT,padx=5)
        self.top.f1.pack()
        self.top.grab_set()
    def return_option(self,id):
        self.result = id
        self.top.destroy()

    def show(self):
        self.parent.wait_window(self.top)
        return self.result