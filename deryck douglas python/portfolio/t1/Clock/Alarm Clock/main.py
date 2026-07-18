import random
from tkinter import font
from tkinter.ttk import Combobox

from assets.scripts.settings import *
import pygame as pg

# global variables
# values
root = None
time_zone = -6
is_mil = False
time_text = ""
alarm_hour = 12
alarm_min = 48
alarm_tag = "PM"
alarm_playing = False
tag_var = ""
random_font = ""

# widgets
time_lbl = ""
font_bttn = ""
top_ui = ""
bottom_ui = ""
stop_bttn = ""
snooze_bttn = ""
set_alarm_bttn = ""
bot_left_ui = ""
bot_center_ui = ""
bot_right_ui = ""
set_alarm_hour_spn = ""
set_alarm_min_spn = ""
alarm_am_tag = ""
alarm_pm_tag = ""
time_zone_cb = ""
mil_std = ""

############ Button action functions #################
def stop_alarm():
    global alarm_playing
    global alarm_min

    alarm_playing = False
    set_alarm_min_spn.config(state=NORMAL)
    set_alarm_hour_spn.config(state=NORMAL)
    alarm_am_tag.config(state=NORMAL)
    alarm_pm_tag.config(state=NORMAL)

    alarm_min += -1
    pg.mixer.music.stop()

def snooze_alarm():
    global alarm_min
    global alarm_hour
    global alarm_tag

    alarm_min += 5
    if alarm_min > 59:
        alarm_hour += 1
        alarm_min += -60

    if alarm_hour > 11 and alarm_tag == "AM":
        alarm_tag = "PM"
    elif alarm_hour > 11 and alarm_tag == "PM":
        alarm_tag = "AM"

    snooze_bttn.config(state=DISABLED)
    pg.mixer.music.stop()

def set_alarm():
    global alarm_tag
    global alarm_min
    global alarm_hour
    global alarm_playing

    alarm_tag = tag_var.get()
    alarm_hour = int(set_alarm_hour_spn.get())
    alarm_min = int(set_alarm_min_spn.get())
    alarm_playing = False

    if is_mil:
        alarm_tag = ""

    set_alarm_min_spn.config(state=DISABLED)
    set_alarm_hour_spn.config(state=DISABLED)
    alarm_am_tag.config(state=DISABLED)
    alarm_pm_tag.config(state=DISABLED)

def change_font():
    global random_font
    random_font = random.choice(list(font.families()))

def play_alarm():
    global alarm_playing
    alarm_playing = True
    snooze_bttn.config(state=NORMAL)
    pg.mixer.music.load("assets/sounds/music/alarmTrack.mp3")
    pg.mixer.music.play(loops=-1, fade_ms=200)

############ update functions #################
def get_time():
    """this function is designed to get the time since the Unix epoch (January 1, 1970)
   and break it down into current time in the time zone that we have selected. it will
   also adjust the time to standard or military as selected by the user it will then
   return a formatted string back to the program where it is called """
    global alarm_playing

    # Get the total number of seconds since the Unix epoch
    total_time = cal.timegm(time.gmtime())
    # Calculate the current second by finding the remainder when total_time is divided by 60
    cur_sec = total_time % 60
    # Calculate the total number of minutes since the Unix epoch
    total_min = total_time // 60
    # Calculate the current minute by finding the remainder when total_min is divided by 60
    cur_min = total_min % 60
    # Calculate the total number of hours since the Unix epoch
    total_hours = total_min // 60
    # Calculate the current hour by finding the remainder when total_hours is divided by 24 (24-hour day)
    cur_hour = total_hours % 24
    # Adjust the current hour based on the time zone
    cur_hour += time_zone
    # Check if the time should be displayed in 12-hour format (non-military time)
    if not is_mil:
        # If the current hour is greater than 11, it's PM, otherwise, it's AM
        if cur_hour > 11:
            tag = "PM"
        else:
            tag = "AM"
        # Convert hour from 24-hour format to 12-hour format if necessary
        if cur_hour > 12:
            cur_hour -= 12
    else:
        # If using military time, leave the tag empty
        tag = ""

    if tag == alarm_tag:
        if cur_hour == alarm_hour:
            if cur_min == alarm_min:
                if not alarm_playing:
                    alarm_playing = True
                    play_alarm()

    # Convert the hour and minute to strings for formatting
    str_hour = str(cur_hour)
    str_min = str(cur_min)
    # Add a leading zero to seconds if it's less than 10 to ensure two-digit format
    if cur_sec < 10:
        str_sec = "0" + str(cur_sec)
    else:
        str_sec = str(cur_sec)
    # Add a leading zero to minutes if it's less than 10 to ensure two-digit format
    if cur_min < 10:
        str_min = "0" + str(cur_min)
    else:
        str_min = str(cur_min)

    # Format the time string with the hour, minute, second, and AM/PM tag (if applicable)
    time_string = str.format("{0:>2}:{1:>2}.{2:>2} {3}", str_hour, str_min, str_sec, tag)
    # Return the formatted time string
    return time_string

def run_clock():
    """this function is called after 1000 ms. Tt is called recursively
   meaning that it will call its self when it executes"""
    cur_time = get_time()
    time_text.set(cur_time)
    root.after(1000, run_clock)

def update_widgets():
    """this function will be called in the update to allow for resizing of the root window
   or any changes that need to be made to widgets during operation"""
    # get the size of the window
    w = root.winfo_width()
    h = root.winfo_height()
    # get the font size based on the height and width
    size = (int(w * .16) + int(h * .09)) // 3  ###### adjust size if needed ######
    # update font with new size
    time_font = font.Font(family=random_font, size=size, weight="bold")
    # set the font of the time LBL
    time_lbl.config(font=time_font)
    # recenter the LBL
    time_lbl.place(x=w // 2, y=h // 2, anchor=CENTER)
    font_bttn.place(x=w // 2, y=20, anchor=CENTER)

    top_ui.config(width=w, height=h * .25)
    bottom_ui.config(width=w, height=h * .25)
    top_ui.place(x=0, y=0)
    bottom_ui.place(x=0, y=h - h * .25)
    mil_std.place(x=0,y=20,anchor=W)
    time_zone_cb.place(x=w,y=20, anchor=E)

def update_bot_ui():
    w = root.winfo_width()
    h = root.winfo_height()

    bot_left_ui.config(width=w / 3)
    bot_center_ui.config(width=w / 3)
    bot_right_ui.config(width=w / 3)

    bot_left_ui.pack(side=LEFT)
    bot_center_ui.pack(side=LEFT)
    bot_right_ui.pack(side=LEFT)

def update():
    """ this is a function that will be called 1 time every ms recursively
   during the running of the main loop"""
    update_widgets()
    update_bot_ui()
    root.after(35, update)

############ setup functions #################
def create_widgets():
    global time_lbl

    global top_ui
    global bottom_ui

    top_ui = Frame(root, width=WIDTH, height=HEIGHT * .25, background="black")
    bottom_ui = Frame(root, width=WIDTH, height=HEIGHT * .25, background="black")

    time_lbl = Label(root, textvariable=time_text, foreground="red", background="black")
    time_lbl.place(x=WIDTH / 2, y=HEIGHT / 2)
    create_top_ui()
    create_bottom_ui()

    top_ui.place(x=0, y=0)
    top_ui.pack_propagate(False)
    bottom_ui.place(x=0, y=HEIGHT - HEIGHT * .25)
    bottom_ui.pack_propagate(False)

def create_top_ui():
    global font_bttn
    global time_zone_cb
    global mil_std
    font_bttn = Button(top_ui, text=str.format("{:^25}", "Change font"), command=change_font, width=20)
    font_bttn.place(x=WIDTH / 2, y=20, anchor=CENTER)
    time_zone_cb = Combobox(top_ui,values=["EST","CST","MST","PST"],width=8,height=35,justify=CENTER)
    time_zone_cb.current(2)
    time_zone_cb.bind("<<ComboboxSelected>>",set_time_zone)
    time_zone_cb.place(x=WIDTH,y=20, anchor=E)

    mil_std = Checkbutton(top_ui, text="Mil/Std",command=setMil)
    mil_std.place(x=0,y=20,anchor=W)

def setMil():
    global is_mil
    global set_alarm_hour_spn
    is_mil = not is_mil
    if is_mil:
        set_alarm_hour_spn.config(from_= 1, to=24)
        alarm_am_tag.config(state=DISABLED)
        alarm_pm_tag.config(state=DISABLED)

    else:
        set_alarm_hour_spn.config(from_= 1, to=12)
        alarm_am_tag.config(state=NORMAL)
        alarm_pm_tag.config(state=NORMAL)

def set_time_zone(trash):
    global time_zone
    if time_zone_cb.get() == "EST":
        time_zone = -4
    elif time_zone_cb.get() == "CST":
        time_zone = -5
    elif time_zone_cb.get() == "MST":
        time_zone = -6
    else:
        time_zone = -7

def create_bottom_ui():
    global stop_bttn
    global snooze_bttn
    global set_alarm_bttn
    global bot_left_ui
    global bot_center_ui
    global bot_right_ui
    global tag_var
    global set_alarm_hour_spn
    global set_alarm_min_spn
    global alarm_am_tag
    global alarm_pm_tag

    bot_left_ui = Frame(bottom_ui, width=WIDTH / 3, height=HEIGHT * .25, background="black")
    bot_center_ui = Frame(bottom_ui, width=WIDTH / 3, height=HEIGHT * .25, background="black")
    bot_right_ui = Frame(bottom_ui, width=WIDTH / 3, height=HEIGHT * .25, background="black")
    bot_left_ui.pack(side=LEFT)
    bot_left_ui.pack_propagate(False)
    bot_center_ui.pack(side=LEFT)
    bot_center_ui.pack_propagate(False)
    bot_right_ui.pack(side=LEFT)
    bot_right_ui.pack_propagate(False)

    stop_bttn = Button(bot_left_ui, text=str.format("{:^25}", "Stop"), command=stop_alarm, width=20)
    stop_bttn.pack()
    snooze_bttn = Button(bot_center_ui, text=str.format("{:^25}", "Snooze"), command=snooze_alarm, width=20)
    snooze_bttn.pack()
    set_alarm_bttn = Button(bot_right_ui, text=str.format("{:^25}", "Set"), command=set_alarm, width=20)
    set_alarm_bttn.pack()

    set_alarm_hour_spn = Spinbox(bot_right_ui, from_=1, to=12, justify="center", width=3)
    set_alarm_min_spn = Spinbox(bot_right_ui, from_=0, to=59, justify="center", width=3)
    set_alarm_hour_spn.pack()
    set_alarm_min_spn.pack()

    tag_var = StringVar(bot_right_ui, 0)
    alarm_am_tag = Radiobutton(bot_right_ui, text="AM", value="AM", variable=tag_var)
    alarm_pm_tag = Radiobutton(bot_right_ui, text="PM", value="PM", variable=tag_var)
    alarm_am_tag.pack()
    alarm_pm_tag.pack()

def root_setup():
    """sets up  and configures the root window"""
    global root
    global time_text
    global random_font
    root = Tk()
    pg.mixer.init()
    root.title(TITLE)
    root.geometry(str(WIDTH) + "x" + str(HEIGHT))
    root.iconbitmap("assets/sprites/clock icon.png")
    root.configure(background=bgColor)
    time_text = StringVar()
    time_text.set(get_time())
    random_font = random.choice(list(font.families()))

def main():
    """main access point this is the starting function of the program"""
    root_setup()
    create_widgets()
    update()
    root.after(1, run_clock)

    root.mainloop()

if __name__ == '__main__':
    '''runs the program if the files name is main'''

    main()


