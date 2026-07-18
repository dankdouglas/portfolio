from tkinter import *
import random
from tkinter import messagebox
import pygame as pg
import os

Title = "Snake"
WIDTH = 800
HEIGHT = 768
cell_count = 12
FPS = 200
TILE_SIZE = WIDTH//cell_count
BODY_PARTS = 3
SNAKE_COLOR = "green"
FOOD_COLOR = "red"
BG_COLOR = "black"
geo_string = str(WIDTH)+"x"+str(HEIGHT)