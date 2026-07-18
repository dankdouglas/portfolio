import random
from tkinter.ttk import Combobox






from assets.scripts.settings import *

class Game():
    def __init__(self):
        self.file = self.load_file("assets/text files/wordbank","r")
        self.word_list, self.hint_list,self.word_list_e, self.hint_list_e,self.word_list_m, self.hint_list_m,self.word_list_h, self.hint_list_h= self.read_file(self.file)
        print(self.file)
        self.num = random.randint(0,len(self.wordlist))
        self.letter_size = 53
        self.word =""
        self.guess=""
        self.hint=self.hintlist[self.num]
        self.word_so_far = "-" * len(self.word)
        self.cur_trys = 0
        self.difficulty = ""
        self.img_list = []
        self.bttn_list = []
        self.letter_list = []
        self.game_over_msg = "Game Over"
        self.root_setup()
        pg.mixer.init()
        self.load_imgs()
        self.max_trys = len(self.img_list)
        self.load_sounds()
        self.create_title()
    def load_imgs(self):
        for i in range(9):
            tempname = str.format("assets/sprites/images/image{}.png",i)
            self.img_list.append(PhotoImage(file=tempname))
    def load_sounds(self):
        pg.mixer.music.load("assets/sounds/music/Fluffing a Duck - Gaming Background Music (HD).mp3")
        self.wrong_guess = pg.mixer.Sound("assets/sounds/fx/Blip_Select46.wav")
        self.jeer = pg.mixer.Sound("assets/sounds/fx/Booing.mp3")
        self.cheer = pg.mixer.Sound("assets/sounds/fx/cheer.wav")
        self.lose_snd = pg.mixer.Sound("assets/sounds/fx/loose.wav")
        self.correct = pg.mixer.Sound("assets/sounds/fx/Pickup_Coin43.wav")
        self.bttn_click = pg.mixer.Sound("assets/sounds/fx/Blip_Select8.wav")
    def create_title(self):
        self.title_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=bg_color)
        Label(self.title_screen,text=TITLE,background=bg_color,foreground=text_color, font= TITLE_FONT).place(x=self.root.winfo_width()/2,y=120,anchor=CENTER)
        Label(self.title_screen, image=self.img_list[7], justify=CENTER).place(x=self.root.winfo_width()/2,y=self.root.winfo_height()/2,anchor=CENTER)
        Button(self.title_screen,text="Play Game", font=BTTN_FONT,command=self.start_game).place(x=self.root.winfo_width()/2,y=800,anchor=CENTER)
        self.title_screen.pack(expand = True,fill=BOTH)
    def start_game(self):
        self.title_screen.destroy()
        self.bttn_click.play()
        self.create_game()
    def create_game(self):
        self.word=""
        pg.mixer.music.play(loops=-1)
        pg.mixer.music.set_volume(.05)
        self.game_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=bg_color)
        self.game_screen.pack(expand=True, fill=BOTH)

        self.dif_selector = Combobox(self.game_screen,values=["Easy","Medium","Hard","Insane"])
        self.dif_selector.current(1)
        # bind needed to change difficulty
        self.display = Label(self.game_screen,image=self.img_list[self.cur_trys],justify=CENTER,background=bg_color)
        self.letter_display = Frame(self.game_screen,background=bg_color,width=self.root.winfo_width(),height=100)
        # we need to add individual letters to hold each lettahs
        length=len(self.word)
        x=self.root.winfo_width()/2 - (length/2*self.letter_size)
        y=7
        for l in self.word_so_far:
            temp = Label(self.letter_display, text= l, justify=CENTER,font=TEXT_FONT,width=3,height=3)
            temp.place(x=x,y=y)
            x += self.letter_size
            self.letter_list.append(temp)



        self.hint_bttn = Button(self.game_screen,text="Get Hint?",width=10,font=BTTN_FONT_S,command=self.show_hint)
        self.guess_bttn = Button(self.game_screen,text="Guess Word",width=10,font=BTTN_FONT_S,command=self.guess_word)

        self.word_input = Entry(self.game_screen,justify=CENTER)
        self.keyboard = Frame(self.game_screen,width=self.root.winfo_width(),background=bg_color)
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.bttn_list =[]
        col =0
        row =0
        for i in range(len(letters)) :
            temp = Button(self.keyboard,text=letters[i],width=2,font="arial 20",command=lambda id=i,letter=letters[i]:self.guess_letter(id,letter))
            temp.grid(row=row,column=col,sticky=NSEW,padx=3,pady=3,)
            temp.grid(row=row,column=col,sticky=NSEW,padx=3,pady=3,)
            self.bttn_list.append(temp)
            col += 1
            if col >12:
                row+=1
                col = 0
        #placement
        #row 0
        self.dif_selector.grid(row=0,column=0,columnspan=3,sticky=NSEW,padx=2.5,pady=2.5,ipadx=5,ipady=5)
        #row 1
        self.display.grid(row=1,column=0,columnspan=3,sticky=NSEW,ipadx=5,ipady=5)
        self.dif_selector.bind("<<ComboboxSelector>>",self.pick_word)
        self.pick_word("")
        # row 2
        self.letter_display.grid(row=2,column=0,columnspan=3,sticky=NSEW)
        # row 3
        self.word_input.grid(row=3,column=0,columnspan=3,sticky=NSEW)
        # row 4
        self.hint_bttn.grid(row=4,column=0,sticky=NSEW,ipadx=2.5,ipady=2.5)
        self.guess_bttn.grid(row=4,column=2,sticky=NSEW,ipadx=2.5,ipady=2.5)
        # row 5
        self.keyboard.grid(row=5,column=0,columnspan = 3,sticky=NSEW,ipadx=2.5,ipady=2.5)

    def create_end(self):
        self.num = random.randint(0,len(self.wordlist))
        self.word = wordlist[self.num].upper()
        self.guess=""
        self.hint=self.hintlist[self.num]
        self.word_so_far = "-" * len(self.word)
        self.cur_trys = 0
        self.end_screen = Frame(self.root, width=self.root.winfo_width(),height=self.root.winfo_height(), background=bg_color)
        self.end_screen.pack(expand=True, fill=BOTH)
        Label(self.end_screen,text=self.game_over_msg,background=bg_color,foreground=text_color, font= TITLE_FONT).place(x=self.root.winfo_width()/2,y=120,anchor=CENTER)
        Label(self.end_screen, image=self.img_list[self.cur_trys], justify=CENTER).place(x=self.root.winfo_width()/2,y=self.root.winfo_height()/2, anchor=CENTER)
        Button(self.end_screen, text="back to title", font=BTTN_FONT, command=self.back_to_title).place(x=self.root.winfo_width() / 2, y=800, anchor=CENTER)
        Button(self.end_screen, text="quit", font=BTTN_FONT, command=self.quit).place(x=self.root.winfo_width() / 2, y=700, anchor=CENTER)
    def end_game(self):
        pg.mixer.music.stop()
        self.game_screen.destroy()
        self.bttn_click.play()
        self.create_end()
    def back_to_title(self):
        self.end_screen.destroy()
        self.bttn_click.play()
        self.create_title()
    def quit(self):
        self.jeer.play()
        self.root.destroy()
    def root_setup(self):
            self.root = Tk()
            self.root.geometry(geoString)
            self.root.title(TITLE)
            self.root.iconbitmap("assets/sprites/icons/hangman-game.ico")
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
    def guess_word(self):
        self.guess = self.word_input.get()
        if self.guess == word:
            self.win()
        else:
            self.lose()
    def guess_letter(self,id,letter):

        if letter in self.word:
            # build word sofar
            self.correct.play()
            #dissable bttn
            self.bttn_list[id].config(state=DISABLED,background="Green")
            new_word=""
            for i in range(len(self.word)):
                if letter == self.word[i]:
                    new_word+=letter
                else:
                    new_word+=self.word_so_far[i]
            self.word_so_far = new_word
            word_so_far = new_word
            self.update_word()

            if self.word_so_far == self.word:
                self.win()
        else:
        # build word sofar
            self.wrong_guess.play()
            # dissable bttn
            self.bttn_list[id].config(state=DISABLED, background="red")
            self.cur_trys+=1
            self.display.config(image=self.img_list[self.cur_trys])
            if self.cur_trys == self.max_trys-1:
                self.lose()
    def win(self):
        self.lose_snd.play()
        self.game_over_msg = "You wid"
        self.end_game()
    def lose(self):
        self.cheer.play()
        self.game_over_msg = "You lose"
        self.end_game()
    def update_word(self):
        if len(self.letter_list )>0:
            for lbl in self.letter_list:
                lbl.destroy()
        length = len(self.word)
        x = self.root.winfo_width() / 2 - (length / 2 * self.letter_size)
        y = 7
        for l in self.word_so_far:
            temp = Label(self.letter_display, text=l, justify=CENTER, font=TEXT_FONT, width=3, height=3)
            temp.place(x=x, y=y)
            x += self.letter_size
            self.letter_list.append(temp)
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
        datalist=file.readlines()
        file.close()
        temp = []
        for i in datalist:
            temp.append(i.replace("\n",""))
        datalist = temp
        word_list = []
        word_list_e = []
        word_list_m = []
        word_list_h = []
        hint_list = []
        hint_list_e = []
        hint_list_m = []
        hint_list_h = []

        for i in range(len(word_list)):
            x= len(word_list[i])

            if x <= 4:
                word_list_e.append(self.wordlist[i])
                hint_list_e.append(self.wordlist[i])
            elif x <=6:
                word_list_m.append(self.wordlist[i])
                hint_list_m.append(self.wordlist[i])
            else:
                word_list_h.append(self.wordlist[i])
                hint_list_h.append(self.wordlist[i])
        print(datalist[24])
        num=0
        for i in datalist:
            print(num)
            a,b =i.split("-")
            num+=1
        file.close()
        return word_list, hint_list,word_list_e, hint_list_e,word_list_m, hint_list_m,word_list_h, hint_list_h
    def pick_word(self,x):
        self.difficulty = self.dif_selector.current()
        match self.difficulty:
            case 0:
                num = random.randint(0,len(self.word_list_e))
                self.word=self.word_list_e[num]
                self.hint=self.hint_list_e[num]
                self.word_so_far = "-"*len(self.word)
            case 1:
                num = random.randint(0,len(self.word_list_m))
                self.word=self.word_list_m[num]
                self.hint=self.hint_list_m[num]
                self.word_so_far = "-"*len(self.word)
            case 2:
                num = random.randint(0,len(self.word_list_h))
                self.word=self.word_list_h[num]
                self.hint=self.hint_list_h[num]
                self.word_so_far = "-"*len(self.word)
            case 3:
                num = random.randint(0,len(self.word_list))
                self.word=self.word_list[num]
                self.hint=self.hint_list[num]
                self.word_so_far = "-"*len(self.word)