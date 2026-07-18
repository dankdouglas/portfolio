from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
import random
import pygame as pg
import os
from PIL import ImageTk,Image

WIDTH = 843
HEIGHT = 980
geoString = str(str(WIDTH)+"x"+str(HEIGHT))
TITLE = "PentaWord"

#lightmode
correct_lm = "#50E45A"
close_lm = "#FCD97B"
wrong_lm = "#B0666C"
bg_color_lm = "#FFF0E0"
highlight_lm = "#DDDDDD"
font_color_lm ="black"
#darkmode
correct_dm = "#71F79F"
close_dm = "#F9EE76"
wrong_dm = "#BA3B46"
bg_color_dm = "#2A2D34"
highlight_dm = "#F58F29"
font_color_dm ="white"
#basemode
correct_bm = "#E04285"
close_bm = "#FCA232"
wrong_bm = "#FA96AA"
bg_color_bm = "#FFCC33"
highlight_bm = "#FA96AA"
font_color_bm ="black"

bg_color = "slate Grey"
bg_color_2 ="dark Grey"
text_color = "black"

TITLE_FONT = "arial 100 bold"
SUB_HEADER_FONT = "arial 80"
BTTN_FONT = "consolas 25 bold"
BTTN_FONT_S = "consolas 10 bold"
TEXT_FONT = "arial 18"



