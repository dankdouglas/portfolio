from assets.scripts.settings import *
from assets.scripts.classes.Food_class import Food
from assets.scripts.classes.Snake_class import Snake

class Game(object):
    def __init__(self):
        self.score =0
        self.dir = "down"
        pg.mixer.init()
        self.get_file_locations()
        self.load_imgs()
        self.load_snds()
        self.root_setup()
        self.create_widgets()
        self.setup_game()
    def create_widgets(self):
        self.header = Label(self.root,text = "Score: {}".format(self.score),font="consolas 20 bold")
        self.canvas = Canvas(self.root,bg=BG_COLOR,width=WIDTH,height=HEIGHT)
        self.header.pack()
        self.canvas.pack()
    def setup_game(self):
        self.canvas.delete(ALL)
        pg.mixer.music.play(-1)
        self.dir = random.choice(["down","right"])
        self.score = 0
        self.food = Food(self)
        self.snake = Snake(self)
        self.root.after(1000, self.tick)
    def get_file_locations(self):
        self.file_location = os.path.dirname(__file__)
        self.file_location = self.file_location.replace("\\assets\\scripts\\classes", "")
        self.assets_folder = os.path.join(self.file_location, "assets")
        self.scripts_folder = os.path.join(self.assets_folder, "scripts")
        self.sounds_folder = os.path.join(self.assets_folder, "snds")
        self.sprites_folder = os.path.join(self.assets_folder, "imgs")
    def load_imgs(self):
        self.icon = os.path.join(self.sprites_folder, "snake.ico")
        # loads in images
        #self.icon = os.path.join(self.sprites_folder,"ttticon.ico")
        #self.main_bg = os.path.join(self.sprites_folder,"win.png")
        #self.menu_bttn = os.path.join(self.sprites_folder, "settings_button.png")
        pass
    def load_snds(self):
        # load in music
        pg.mixer.music.load(os.path.join(self.sounds_folder,"bgmusic.mp3"))
        pg.mixer.music.set_volume(0.2)
        self.eatfx=pg.mixer.Sound(os.path.join(self.sounds_folder,"apple_bite.wav"))
        self.diefx = pg.mixer.Sound(os.path.join(self.sounds_folder, "deathsound.wav"))
        pass
    def root_setup(self):
        self.root = Tk()
        self.root.resizable(0, 0)
        self.root.geometry(geo_string)
        self.root.title(Title)
        self.root.iconbitmap(self.icon)

        self.root.bind("<Left>",lambda event:self.change_direction("left"))
        self.root.bind("<Right>",lambda event:self.change_direction("right"))
        self.root.bind("<Up>",lambda event:self.change_direction("up"))
        self.root.bind("<Down>",lambda event:self.change_direction("down"))

        self.root.bind("<a>",lambda event:self.change_direction("left"))
        self.root.bind("<d>",lambda event:self.change_direction("right"))
        self.root.bind("<w>",lambda event:self.change_direction("up"))
        self.root.bind("<s>",lambda event:self.change_direction("down"))

        self.root.bind("<Escape>",lambda event:self.quit_game())
    def quit_game(self):
        self.root.destroy()
        quit()
    def change_direction(self,dir):
        self.dir = dir
    def play(self):
        self.root.mainloop()
    def tick(self):
        x,y = self.snake.coordinates[0]
        if self.dir == "up":
            y -= int(TILE_SIZE)
        elif self.dir == "down":
            y += int(TILE_SIZE)
        if self.dir == "left":
            x -= int(TILE_SIZE)
        elif self.dir == "right":
            x += int(TILE_SIZE)
        self.snake.coordinates.insert(0,[x,y])
        sq = self.canvas.create_rectangle(x, y, x + TILE_SIZE, y + TILE_SIZE, fill=SNAKE_COLOR)
        self.snake.squares.insert(0,sq)
        if x == self.food.coordinates[0] and y == self.food.coordinates[1]:
            self.score += 1
            self.eatfx.play()
            self.header.config(text="Score: {}".format(self.score))
            self.canvas.delete("Food")
            self.food = Food(self)
        else:
            del self.snake.coordinates[-1]
            self.canvas.delete(self.snake.squares[-1])
            del self.snake.squares[-1]
        if ((self.food.coordinates[0]<0 or self.food.coordinates[0]>WIDTH) or (self.food.coordinates[1]<0 or self.food.coordinates[1]>HEIGHT)):
            self.canvas.delete("Food")
            self.food = Food(self)
        for x, y in self.snake.coordinates:
            if int(x) == int(self.food.coordinates[0]) and int(y) == int(self.food.coordinates[1]):
                self.canvas.delete("Food")
                self.food = Food(self)
        if self.check_collisions():
            self.end_game()
            return
        self.root.after(FPS,self.tick)
    def check_collisions(self):
        x,y = self.snake.coordinates[0]
        if(x<0 or x>WIDTH-TILE_SIZE) or (y<0 or y>HEIGHT-TILE_SIZE):
            return True
        for part in self.snake.coordinates[1:]:
            if x == part[0] and y == part[1]:
                return True
        return False
    def end_game(self):
        print("end")
        pg.mixer.music.fadeout(1000)
        self.diefx.play()
        self.canvas.delete(ALL)
        self.canvas.create_text(WIDTH/2,HEIGHT*.25,text="You Died",font="consolas 70 bold",fill="red")
        self.canvas.create_text(WIDTH/2,HEIGHT/2,text="Jame Over",font="consolas 70 bold",fill="red")
        answer = messagebox.askyesno("Game Over", "playe again?")
        if answer:
            self.root.after(1000,self.setup_game)
        else:
            self.root.after(1000,self.quit_game)