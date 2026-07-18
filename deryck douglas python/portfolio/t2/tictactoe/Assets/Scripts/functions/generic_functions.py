import random
def ask_yes_no(question):
    """asks yes or no, gets input for valid response(true,false)"""
    y=["y","yes","si","oui","ja","ok","sure","1","affirmative","yse"]
    n=["n","no","niet","nope","nien","please no","applebees","0","negative","on"]
    while True:
        ans = input(question+"? y/n").lower()
        if ans in y:
            return True
        elif ans in n:
            return False
        else:
            print("valid options")
            print(y)
            print(n)
def get_int_in_range(prompt,low,high):
    """gets valid integer number from user in correct range"""
    while True:
        num = input(prompt)
        if num.isdigit():
            num = int(num)
            if num >= low and num <= high:
                return num

        print("only valid numbers in range accepted")
def get_float_in_range(prompt,low,high):
    """gets valid integer number from user in correct range"""
    while True:
        num = input(prompt)
        if check_for_float(num):
            num = float(num)
            if num >= low and num <= high:
                return num

        print("only valid numbers in range accepted")
def check_for_float(numstr):
    if "." in numstr:
        t = numstr.replace(".","")
        return t.isdecimal()
    else:
        return numstr.isdecimal()
    return False
def get_float_in_range2(prompt, low, high):
    """gets valid integer number from user in correct range"""
    while True:
        num = input(prompt)
        try:
            num = float(num)
            if num >= low and num <= high:
                return num
        except:
            print("only valid numbers in range accepted")
        print("only valid numbers in range accepted")
def display_menu(prompt,question="press enter to continue",opt_list=[],w=100):
    """display a list of options and allows user to select one. returning a respective command"""

    print("*"*int(w+2))
    print(str.format("*{0:^{1}}*"," ",str(w)))
    print(str.format("*{0:^{1}}*"," ",str(w)))

    list = split_text(prompt,w-20)
    for p in list:
        print(str.format("*{0:^{1}}*",p,w))

    print(str.format("*{0:^{1}}*"," ",str(w)))
    print(str.format("*{0:^{1}}*"," ",str(w)))
    print("*"*(w+2))

    if len(opt_list)>1:

        for i in range(len(opt_list)):
            print(str.format("{0:^{3}}({1:^2}): ---> {2:<100}", " ",str(i+1), opt_list[i],w//2-20))
        answer = get_float_in_range(question,1,len(opt_list))
        return answer

    else:
        input(question)

def roll_dice(dice_amount,sides):
    """uses dice amound and sides amount to roll many types of dice, returning total value"""
    try:
        rolls=[]
        for i in range(dice_amount):
            roll = random.randint(1,sides)
            rolls.append(roll)
        return rolls, sum(rolls)
    except:
        print("error")
        return rolls, sum(rolls)

def split_text(text,char):

    lines = (len(text)//char)+1
    sp=0
    ep = len(text)//lines
    list =[]

    for x in range(lines):
        ep = sp + char
        if ep>= len(text):
            ep = len(text)
        else:
            while ep < len(text) and text[ep] != " ":
                ep +=1
        t= text[sp:ep].strip()
        list.append(t)

        sp = ep + 1
    return list

if __name__ == "__main__":
    print("this is a library, not a program")