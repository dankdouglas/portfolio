import random
from tkinter.ttk import Combobox

from PIL.ImageOps import expand

from assets.scripts.settings import *

class Game():
    def __init__(self):
        pg.mixer.init()
        self.root = Tk()
        self.load_imgs()
        self.load_sounds()
        self.root_setup()
        #pg.mixer.music.play(loops=-1)
        #pg.mixer.music.set_volume(.05)


        self.cur_correct_bm = correct_bm
        self.cur_close_bm = close_bm
        self.cur_wrong_bm = wrong_bm
        self.cur_bg_color_bm = bg_color_bm
        self.cur_highlight_bm = highlight_bm
        self.cur_font_color_bm = font_color_bm

        self.file = self.load_file(os.path.join(self.text_files_folder,"five_letter_words.txt"),"r")

        self.word_bank = self.read_file(self.file)


        self.create_title()
    def load_imgs(self):
        self.file_location = os.path.dirname(__file__)
        self.file_location = self.file_location.replace("\\assets\\scripts\\classes","")
        self.assets_folder = os.path.join(self.file_location,"assets")
        self.scripts_folder = os.path.join(self.assets_folder, "scripts")
        self.sounds_folder = os.path.join(self.assets_folder, "sounds")
        self.sprites_folder = os.path.join(self.assets_folder, "sprites")
        self.text_files_folder = os.path.join(self.assets_folder, "text files")
        self.fx_folder = os.path.join(self.sounds_folder, "fx")
        self.music_folder = os.path.join(self.sounds_folder, "music")
        self.icons_folder = os.path.join(self.sprites_folder, "icons")
        self.images_folder = os.path.join(self.sprites_folder, "images")

        self.icon = os.path.join(self.icons_folder,"word.ico")
        self.title_img = os.path.join(self.images_folder,"titleimage2.png")
        self.title_img = PhotoImage(file=self.title_img)
        self.rules_img = os.path.join(self.images_folder,"rules.png")
        self.rules_img = PhotoImage(file=self.rules_img)
    def load_sounds(self):
        pg.mixer.music.load(os.path.join(self.music_folder,"Son Of A Rocket.mp3"))
        self.bttn_click = pg.mixer.Sound(os.path.join(self.fx_folder,"ButtonClick.mp3"))
        self.win_sound = pg.mixer.Sound(os.path.join(self.fx_folder,"GameWin.mp3"))
        self.lose_sound = pg.mixer.Sound(os.path.join(self.fx_folder,"LoseGame.mp3"))
    def create_title(self):
        self.title_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=self.cur_bg_color_bm)
        #Label(self.title_screen,text=self.title_img,background=self.cur_bg_color,foreground=self.cur_font_color_bm, font= TITLE_FONT).place(x=self.root.winfo_width()/2,y=120,anchor=CENTER)
        Label(self.title_screen, image=self.title_img, justify=CENTER).place(x=self.root.winfo_width()/2,y=self.root.winfo_height()/2,anchor=CENTER)
        Button(self.title_screen,text="Play Game", font=BTTN_FONT,command=self.start_game, width= 15, background= self.cur_highlight_bm,foreground=self.cur_font_color_bm,activebackground=self.cur_bg_color_bm).place(x=self.root.winfo_width()/2+-174,y=930,anchor=CENTER)
        Button(self.title_screen,text="Rules", font=BTTN_FONT,command=self.start_rules, width= 15, background= self.cur_highlight_bm,foreground=self.cur_font_color_bm,activebackground=self.cur_bg_color_bm).place(x=self.root.winfo_width()/2+175,y=930,anchor=CENTER)
        self.title_screen.pack(expand = True,fill=BOTH)
    def create_rules(self):
        self.rules_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=self.cur_bg_color_bm)
        #Label(self.title_screen,text=self.title_img,background=self.cur_bg_color,foreground=self.cur_font_color_bm, font= TITLE_FONT).place(x=self.root.winfo_width()/2,y=120,anchor=CENTER)
        Label(self.rules_screen, image=self.rules_img, justify=CENTER).place(x=self.root.winfo_width()/2,y=self.root.winfo_height()/2,anchor=CENTER)
        Button(self.rules_screen,text="Back", font=BTTN_FONT,command=lambda:self.back_to_title(self.rules_screen), width= 15, background= self.cur_highlight_bm,foreground=self.cur_font_color_bm,activebackground=self.cur_bg_color_bm).place(x=self.root.winfo_width()/2,y=930,anchor=CENTER)
        self.rules_screen.pack(expand = True,fill=BOTH)
    def start_game(self):
        self.title_screen.destroy()
        self.bttn_click.play()
        self.create_game()
    def start_rules(self):
        self.title_screen.destroy()
        self.bttn_click.play()
        self.create_rules()



    def create_game(self):
        self.word = random.choice(self.word_bank)
        print(self.word)
        self.maxtrys = 6
        self.cur_try = 0
        self.cur_letter = 0

        self.board = []
        tile_width= 75
        tile_height = 100

        self.game_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=bg_color)
        self.game_screen.rowconfigure(0,weight=4)
        self.game_screen.rowconfigure(1,weight=1)


        self.keyboard_frame = Frame(self.game_screen,width=self.root.winfo_width(),background=self.cur_bg_color_bm)

        self.keyboard_frame.columnconfigure(0,weight=1)
        self.keyboard_frame.columnconfigure(1,weight=8)
        self.keyboard_frame.columnconfigure(0,weight=1)
        self.keyboard = Frame(self.keyboard_frame,background=self.cur_bg_color_bm)
        letters = "QWERTYUIOPASDFGHJKLZXCVBNM"
        self.bttn_list = []
        col = 0
        row = 0
        for i in range(len(letters)):
            temp = Button(self.keyboard, text=letters[i], width=2, font="arial 20",command=lambda id=i, letter=letters[i]: self.guess_letter(id, letter))
            temp.grid(row=row, column=col, sticky=NSEW, padx=3, pady=3, )
            self.bttn_list.append(temp)
            col += 1
            if col >= 10 and row == 0:
                row += 1
                col = 1
            if col >= 10 and row == 1:
                row += 1
                col = 1
        # todo change lamba to backspace and submit
        self.bsbttn = Button(self.keyboard, text="<", width=2, font="arial 20",command=lambda id=i, letter=letters[i]: self.backspace())
        self.bsbttn.grid(row=1, column=0, rowspan=2, sticky=NSEW, padx=3, pady=3, )
        self.etbttn = Button(self.keyboard, text="Enter", width=2, font="arial 20",command=lambda id=i, letter=letters[i]: self.submit_word())
        self.etbttn.grid(row=2, column=8, columnspan=2, sticky=NSEW, padx=3, pady=3, )

        Label(self.keyboard_frame,background=self.cur_bg_color_bm,width= 22).grid(row=0,column=0,sticky=NSEW)
        self.keyboard.grid(row=0,column=1,sticky=NSEW)
        Label(self.keyboard_frame, background=self.cur_bg_color_bm,width=22).grid(row=0, column=2, sticky=NSEW)

        self.board_frame = Frame(self.game_screen,width=self.root.winfo_width(),background=self.cur_bg_color_bm)
        x = self.root.winfo_width()/2-(len(self.word)/2*tile_width)
        y =20
        for row in range(self.maxtrys):
            tempList = []
            for col in range(len(self.word)):
                temp = Label(self.board_frame,text="",justify=CENTER,font=TEXT_FONT,width=4,height=3,background="slate gray",foreground="black")
                temp.place(x=x,y=y)
                tempList.append(temp)
                x+=tile_width
            self.board.append(tempList)
            y += tile_height
            x = self.root.winfo_width() / 2 - (len(self.word) / 2 * tile_width)

        print(self.board)


        self.board_frame.grid(row=0,column=0,sticky=NSEW)
        self.keyboard_frame.grid(row=1, column=0, sticky=NSEW)
        self.game_screen.pack(expand= True,fill=BOTH)




    def create_end(self,mssg):
        self.game_over_msg = mssg
        self.end_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=bg_color)
        self.end_screen.pack(expand=True, fill=BOTH)
        Label(self.end_screen,text=self.game_over_msg,background=self.cur_bg_color_bm,foreground=self.cur_font_color_bm, font= TITLE_FONT).place(x=self.root.winfo_width()/2,y=120,anchor=CENTER)
        Label(self.end_screen,text=self.word,background=self.cur_bg_color_bm,foreground=self.cur_font_color_bm, font= TITLE_FONT).place(x=self.root.winfo_width()/2,y=320,anchor=CENTER)
        Button(self.end_screen, text="back to title", font=BTTN_FONT, command=lambda:self.back_to_title(self.end_screen)).place(x=self.root.winfo_width() / 2, y=800, anchor=CENTER)
        Button(self.end_screen, text="quit", font=BTTN_FONT, command=self.quit).place(x=self.root.winfo_width() / 2, y=700, anchor=CENTER)

    def end_game(self,msg=""):
        pg.mixer.music.stop()
        self.game_screen.destroy()
        self.bttn_click.play()
        self.create_end(msg)
    def back_to_title(self,cur_frame):
        cur_frame.destroy()
        self.bttn_click.play()
        self.create_title()
    def quit(self):
        # self.jeer.play()
        self.root.destroy()
    def root_setup(self):

            self.root.geometry(geoString)
            self.root.title(TITLE)
            self.root.iconbitmap(self.icon)
            self.root.resizable(0, 0)
    def play(self):
        print("playing")
        self.root.mainloop()
    def show_hint(self):
        answer = messagebox.askyesno("Get hint?","hint = -1 try")
        if answer:
            if self.cur_trys <= self.max_trys - 3:
                messagebox.showinfo("Get hint?")
                self.cur_trys+=1
                self.display.config(image=self.img_list[self.cur_trys])
            else:
                messagebox.showwarning("Get a Hint?","you dont have enough trys")
                self.hint_bttn.config(state=DISABLED)

    def load_file(self,file_name,perm):
        try:
            file = open(file_name,perm)
        except:
            print("that crap dont exist lol")
            file = open(file_name,"w")
            file.close()
            file = open(file_name, perm)
        return file
    def read_file(self,file):
        words =file.readlines()
        file.close()
        temp_list = []
        for word in words:
            temp = word.replace("\n","").upper()
            temp_list.append(temp)
        return temp_list
    def pick_word(self,x):
        pass
    def guess_letter(self,id,letter):
        if self.cur_letter < len(self.word):
            self.bttn_click.play()
            self.board[self.cur_try][self.cur_letter].config(text=letter)
            self.cur_letter +=1
    def backspace(self):
        if self.cur_letter > 0:
            self.bttn_click.play()
            self.board[self.cur_try][self.cur_letter-1].config(text="")
            self.cur_letter += -1
    def submit_word(self):
        if self.cur_letter == len(self.word):
            new_word =""
            for i in range(len(self.board[self.cur_try])):
                self.bttn_click.play()
                new_word += self.board[self.cur_try][i]["text"]
                new_word = new_word.upper()
            if new_word in self.word_bank:
                correct_count = 0
                for i in range(len(self.board[self.cur_try])):
                    l = self.board[self.cur_try][i]["text"]
                    if l == self.word[i]:
                        correct_count += 1
                        self.board[self.cur_try][i].config(background=self.cur_correct_bm)
                    elif l in self.word:
                        self.board[self.cur_try][i].config(background=self.cur_close_bm)
                    else:
                        self.board[self.cur_try][i].config(background=self.cur_wrong_bm)

                    for bttn in self.bttn_list:
                        if bttn["text"]==l:
                            if l == self.word[i]:
                                bttn.config(background=self.cur_correct_bm)
                            elif l in self.word:
                                bttn.config(background=self.cur_close_bm)
                            else:
                                bttn.config(background=self.cur_wrong_bm)
                self.cur_try+=1
                self.cur_letter=0
                if correct_count == len(self.word):
                    self.win_sound.play()
                    self.win_lose(True)
                elif self.cur_try >= self.maxtrys:
                    self.lose_sound.play()
                    self.win_lose(False)
            else:
                #todo play error sfx
                pass
    def win_lose(self,win):
        if win:
            self.end_game(msg="You win")
        else:
            self.end_game(msg="You lose. the word was:")