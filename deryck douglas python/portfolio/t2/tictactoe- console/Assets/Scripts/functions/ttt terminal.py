from generic_functions import*
#board functions
def make_tictactoe_board(token,sqrs):
    """make a new fresh good looking tic tac tow board to play on with empty spaces"""
    board=[]
    for i in range(sqrs):
        board.append(token)
    return board


def make_display_board(sqrs):
    """make a new fresh good looking tic tac tow board to play on with empty spaces"""
    board=[]
    for i in range(sqrs):
        board.append(str(i+1))
    return board


def display_board(board):
    """display a given board"""
    print(str.format("{:^127}",str.format("{:^3}|{:^3}|{:^3}",board[0],board[1],board[2])))
    print(str.format("{:^127}","-----------"))
    print(str.format("{:^127}", str.format("{:^3}|{:^3}|{:^3}", board[3], board[4], board[5])))
    print(str.format("{:^127}","-----------"))
    print(str.format("{:^127}", str.format("{:^3}|{:^3}|{:^3}", board[6], board[7], board[8])))


def update_board(board,token,spot,empty):
    if board[spot-1]==empty:
        board[spot-1]=token
        return board


#game functions
def pick_token(x,o):
    rolls,total=roll_dice(3,6)
    pnum=get_int_in_range("pick a number between 1 and 18",1,18)
    cnum=random.randint(1,18)
    print("you picked "+str(pnum)+" and i picked"+str(cnum)+" and the number was"+str(total))
    if cnum == pnum:
        if cnum <=17:
            cnum=cnum+1
        else:
            cnum=cnum-1


    pdist=total-pnum
    cdist=total-cnum
    if pdist <0:
        pdist= pdist*-1
    if cdist < 0:
        cdist = cdist * -1
    if pdist == cdist:
        if pnum < total:
            player_token=x
            comp_token= o
        else:
            player_token = o
            comp_token = x
        print("your will play as " + str(player_token) + " and i will play as " + str(comp_token))
        return player_token, comp_token
    if pdist < cdist:
        player_token = x
        comp_token = o
    else:
        player_token = o
        comp_token = x
    print("your will play as"+str(player_token)+"and i will play as"+str(comp_token))
    return player_token,comp_token


def switch_turns(turn,x_token,o_token):
    if turn == x_token:
        turn = o_token
    else:
        turn = x_token
    return turn


def check_for_win(board,empty):
    ways_to_win=[
        [0,1,2],[3,4,5],[6,7,8],# row wins
        [0,3,6],[1,4,7],[2,5,8], # column wins
        [0,4,8],[2,4,6] # diagnal wins
    ]


    for row in ways_to_win:
        temp =[]
        for i in row:
            temp.append(board[i])
        t = set(temp)
        l = list(t)
        if len(l)==1:
            if l[0]!=empty:
                return l[0]
    if empty not in board:
        return "tie"
    return None


def get_good_moves(board,empty):
    moves_list=[]
    for i in range(0,len(board)):
        if board[i]== empty:
            moves_list.append(i+1)
    return moves_list


def end_game(win):
    print(win)


#player functions
def player_turn(board,empty):
    trys=0
    while True:
        num=get_int_in_range("pick your spot",1,9)
        if board[num-1] == empty:
            return num
        else:
            print("ur a stinky cheater poo poo")
            trys+=1


        if trys >=3:
            input("you are a cheater (ai wins by table flip)")
            quit()


#ai functions
def ai_turn(board,ai_token,player_token,empty):
    spot=0
    if ai_token == "x":
        bestMoves =[1,9,3,7,2,4,6,8,5]
    else:
        bestMoves =[5,1,3,7,9,2,4,6,8]
    posMoves= get_good_moves(board,empty)
    tempBoard=board[0:9]
    # check if ai can win
    for m in posMoves:
        tempBoard = update_board(tempBoard,ai_token,m,empty)
        w = check_for_win(tempBoard,empty)
        if w == ai_token:
            spot = m
            return spot
        else:
            tempBoard= board[0:9]
    #if player can win
    for m in posMoves:
        tempBoard = update_board(tempBoard,player_token,m,empty)
        w= check_for_win(tempBoard,empty)
        if w == player_token:
            spot = m
            return spot
        else:
            tempBoard= board[0:9]
    #best move if not win
    for m in bestMoves:
        if m in posMoves:
            spot = m
            return spot


def main():
    x_token ="x"
    o_token = "o"
    empty = ""
    total_sqrs =9
    cur_turn=x_token
    total_W=0
    total_T = 0
    total_L = 0
    # def data
    while True:
        #game loop
        answer = display_menu("welcome to tic tac toe",w=150,question="are u ready to play?",opt_list=["yes","no"])
        if answer ==1:
            board=make_tictactoe_board(empty,total_sqrs)
            dispboard = make_display_board(total_sqrs)
            display_board(dispboard)
            answer = display_menu("use the numbers 1-9 to select ur square")
            player,comp = pick_token(x_token,o_token)
            # ask if you want x or o
            # reset board
        else:
            break
        while True:
            #turn loop
            # display the board
            display_board(board)
            if cur_turn == x_token:
                if cur_turn == player:
                    spot = player_turn(board,empty)
                    #player turn
                    board=update_board(board,player,spot,empty)
                else:
                    spot = ai_turn(board,comp,player,empty)


                    board = update_board(board, comp, spot,  empty)
            else:
                if cur_turn == player:
                    spot = player_turn(board, empty)


                    board = update_board(board, player, spot, empty)
                else:
                    spot = ai_turn(board,comp,player,empty)


                    board = update_board(board, comp, spot, empty)
            #check for a win lose or tie
            win= (board,empty)
            if win:
                display_board(board)
                end_game(win)
                #break turn loop
                break
            #switch the turns
            #if turn == 0:
            #ai turn
            #update the board
            #switch the turns
            cur_turn = switch_turns(cur_turn,x_token,o_token)
            #if tw == 3:
            #break


    #ask to play again
main()


