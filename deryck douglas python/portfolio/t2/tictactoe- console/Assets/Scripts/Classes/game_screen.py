from Assets.Scripts.Classes.base_window import BaseWindow

from Assets.Scripts.settings import *


class GamePage(BaseWindow):
    def __init__(self, master, game):
        # Initialize the base window with specific configurations
        super().__init__(master, game,
                         is_full=True,  # Fullscreen mode
                         menu_bttn_img="metal gears.jpg",  # Menu button image
                         bg_img_name="win.png",  # Background image
                         quit_bttn_img="images.jpg",  # Quit button image
                         title="Tic Tac Toe",  # Window title
                         has_play_area=True  # Includes play area
                         )
        self.x_token = "X"
        self.o_token = "O"
        self.empty = " "
        self.total_sqrs = 9
        self.turn = self.x_token
        # Initialize game statistics
        self.wTotal = 0  # Wins total
        self.lTotal = 0  # Losses total
        self.tTotal = 0  # Ties total

        self.player1_token = self.o_token
        self.player2_token = self.x_token

        self.board = self.make_new_tictactoe_board(self.total_sqrs,self.empty)


        # Create StringVar objects to dynamically update UI elements
        self.wins = StringVar()
        self.lose = StringVar()
        self.tie = StringVar()

        # Set initial values for the stats
        self.wins.set(f"Wins = {self.wTotal}")
        self.lose.set(f"Loses = {self.lTotal}")
        self.tie.set(f"Ties = {self.tTotal}")

        # Variable to track whose turn it is
        self.turn_text = StringVar()
        self.turn_text.set("X's Turn")

        self.createWidgets()
        if self.turn==self.player2_token:
            self.ai_turn(self.board,self.player2_token,self.player1_token)


    def createWidgets(self):
        # Configure rows and columns of the play area for dynamic resizing
        self.play_area.rowconfigure(0, weight=1)  # Row for win/lose/tie labels
        self.play_area.rowconfigure(1, weight=1)  # Row for turn label
        self.play_area.rowconfigure(2, weight=8)  # Row for the game board
        self.play_area.columnconfigure(0, weight=1)
        self.play_area.columnconfigure(1, weight=1)
        self.play_area.columnconfigure(2, weight=1)

        # Create labels to display game statistics and current turn
        self.win_lbl = Label(self.play_area, textvariable=self.wins, width=15, height=3, font="arial 18", anchor=CENTER,
                             justify=CENTER)
        self.lose_lbl = Label(self.play_area, textvariable=self.lose, width=15, height=3, font="arial 18", anchor=CENTER,
                              justify=CENTER)
        self.tie_lbl = Label(self.play_area, textvariable=self.tie, width=15, height=3, font="arial 18", anchor=CENTER,
                             justify=CENTER)
        self.turn_lbl = Label(self.play_area, textvariable=self.turn_text, width=15, height=3, font="arial 18",
                              anchor=CENTER, justify=CENTER)

        # Arrange the labels in the play area using a grid layout
        self.win_lbl.grid(row=0, column=0, sticky=NSEW)  # Wins label
        self.lose_lbl.grid(row=0, column=1, sticky=NSEW)  # Losses label
        self.tie_lbl.grid(row=0, column=2, sticky=NSEW)  # Ties label
        self.turn_lbl.grid(row=1, column=0, sticky=NSEW, columnspan=3)  # Turn label spans 3 columns

        # Create a list to store button references (for the game board)
        self.bttn_list = []
        # Create a frame to contain the game board
        self.board_frame = Frame(self.play_area, background="black")
        # Generate 3x3 grid of buttons for the Tic-Tac-Toe game
        i = 0
        for row in range(3):
            for col in range(3):
                # Create each button with appropriate styling
                btn = Button(self.board_frame, text=self.empty, width=11, height=5, font="arial 25 bold",
                             command=lambda id=i: self.pick_spot(id), anchor=CENTER, justify=CENTER)
                # Place the button in the grid
                btn.grid(row=row, column=col, sticky=NSEW, ipadx=5, ipady=5, padx=5, pady=5)
                # Add the button to the button list
                self.bttn_list.append(btn)
                i+=1

        # Add the game board frame to the play area
        self.board_frame.grid(row=2, column=0, columnspan=3, sticky=NSEW)

    def pick_spot(self,id):
        self.board[id]=self.turn
        print(self.board)
        self.bttn_list[id].config(text=self.turn,state="disabled")
        if self.turn == self.x_token:
            self.bttn_list[id].config(background="red")
        else:
            self.bttn_list[id].config(background="blue")

        # win = self.check_for_win(self.board)
        # if win:
        #     if win == self.player1_token:
        #         self.wTotal +=1
        #     elif win == self.player2_token:
        #         self.lTotal +=1
        #     elif win == "Tie":
        #         self.tTotal +=1
        #
        #     self.wins.set(f"Wins = {self.wTotal}")
        #     self.lose.set(f"Loses = {self.lTotal}")
        #     self.tie.set(f"Ties = {self.tTotal}")
        #     if self.wTotal >= 3 or self.lTotal >=3:
        #         self.end_game()
        #     else:
        #         self.reset_board()
        #         return
        self.turn = self.switch_turn(self.turn,self.x_token,self.o_token)

    def reset_board(self):
        print("in reset")
        for bttn in self.bttn_list:
            bttn.config(text=self.empty,state="normal",background="white")
        self.board = self.make_new_tictactoe_board(self.total_sqrs,self.empty)
        self.turn = self.x_token
        self.player1_token = self.x_token
        self.player2_token = self.o_token
        self.turn_text.set(self.turn + "'s Turn")
        print(self.board)


    def end_game(self):
        self.game.load_gameOver_screen(self.wTotal,self.lTotal,self.tTotal)
        self.destroy()

    def make_new_tictactoe_board(self,squares, token):
        """Creates a new Tic-Tac-Toe board with specified number of squares and initializes each with the given token."""
        board = []
        for i in range(squares):
            board.append(token)
        return board

    def switch_turn(self, turn, x, o):
        """Switches the turn between 'X' and 'O'."""
        if turn == x:
            turn = o
        else:
            turn = x
        self.turn_text.set(turn+"'s Turn")
        if turn == self.player2_token:
            self.ai_turn(self.board,self.player2_token,self.player1_token)
        return turn

        # if self.turn == x:
        #     self.turn = o
        # else:
        #     self.turn = x
        # self.turn_text.set(self.turn + "'s Turn")
        # if self.turn == self.player2_token:
        #     self.ai_turn(self.board, self.player2_token, self.player1_token)
        # return

    def check_for_win(self,board):
        """Defines the winning combinations for Tic-Tac-Toe."""
        ways_to_win = [
            [0, 1, 2],  # Top row
            [3, 4, 5],  # Middle row
            [6, 7, 8],  # Bottom row
            [0, 3, 6],  # Left column
            [1, 4, 7],  # Middle column
            [2, 5, 8],  # Right column
            [0, 4, 8],  # Diagonal from top-left
            [2, 4, 6]  # Diagonal from top-right
        ]
        for row in ways_to_win:
            temp = []
            for i in row:
                temp.append(board[i])
            tempset = set(temp)
            l = list(tempset)
            if len(l) == 1:
                if l[0] != " ":
                    return l[0]
        if " " not in board:
            return "Tie"
        return None

    def moves(self,board):
        moves = []
        for i in range(0, len(board)):
            if board[i] == " ":
                moves.append(i)
        return moves

    def ai_turn(self,board, ai_token, player_token):
        """Placeholder function for AI's move (not yet implemented)."""
        spot = 0
        if ai_token == self.o_token:
            bestMoves = [4, 0, 2, 6, 8, 1, 3, 5, 7]
        else:
            bestMoves = [0, 8, 2, 6, 1, 3, 5, 7, 4]
        posmmoves = self.moves(board)
        tempboard = board[0:9]
        # check if ai can win
        for move in posmmoves:
            tempboard[move]=ai_token
            w = self.check_for_win(tempboard)
            if w == ai_token:
                spot = move
                self.pick_spot(spot)
                return
            else:
                tempboard = board[0:9]
        # check if player can win
        for move in posmmoves:
            tempboard[move]=player_token
            w = self.check_for_win(tempboard)
            if w == player_token:
                spot = move
                self.pick_spot(spot)
                return
            else:
                tempboard = board[0:9]
        # pick spot from  best moves
        for move in bestMoves:
            if move in posmmoves:
                spot = move
                self.pick_spot(spot)
                return