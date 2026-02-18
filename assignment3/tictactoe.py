# Task 6: More on Classes
class TictactoeException(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class Board:
    # class variable
    valid_moves = [
        "upper left", "upper center", "upper right",
        "middle left", "center", "middle right",
        "lower left", "lower center", "lower right"
    ]

    # creates a list of lists, 3x3
    def __init__(self):
        self.board_array = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]
        self.turn = "X"
        self.last_move = None

    # converts the board into a displayable string
    def __str__(self):
        lines = []
        lines.append(f" {self.board_array[0][0]} | {self.board_array[0][1]} | {self.board_array[0][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[1][0]} | {self.board_array[1][1]} | {self.board_array[1][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[2][0]} | {self.board_array[2][1]} | {self.board_array[2][2]} \n")
        return "".join(lines)

    def move(self, move_string):
        if move_string not in Board.valid_moves:
            raise TictactoeException("That's not a valid move.")

        move_index = Board.valid_moves.index(move_string)
        row = move_index // 3
        column = move_index % 3

        if self.board_array[row][column] != " ":
            raise TictactoeException("That spot is taken.")

        self.board_array[row][column] = self.turn
        self.last_move = move_string

        if self.turn == "X":
            self.turn = "O"
        else:
            self.turn = "X"

    # to see if the game is over
    def whats_next(self):
        cat = True
        for i in range(3):
            for j in range(3):
                if self.board_array[i][j] == " ":
                    cat = False
                else:
                    continue
                break
            else:
                continue
            break

        # check wins
        win = False

        # check rows
        for i in range(3):
            if self.board_array[i][0] != " ":
                if self.board_array[i][0] == self.board_array[i][1] and self.board_array[i][1] == self.board_array[i][2]:
                    win = True
                    break

        # check columns
        if not win:
            for i in range(3):
                if self.board_array[0][i] != " ":
                    if self.board_array[0][i] == self.board_array[1][i] and self.board_array[1][i] == self.board_array[2][i]:
                        win = True
                        break

        # check diagonals
        if not win:
            if self.board_array[1][1] != " ":
                if self.board_array[0][0] == self.board_array[1][1] and self.board_array[2][2] == self.board_array[1][1]:
                    win = True
                if self.board_array[0][2] == self.board_array[1][1] and self.board_array[2][0] == self.board_array[1][1]:
                    win = True

        # if someone win:
        if win:
            if self.turn == "O":
                return (True, "X has won")
            else:
                return (True, "O has won")

        # if not win, check cat
        if cat:
            return (True, "Cat's Game")

        # otherwise the game continues
        if self.turn == "X":
            return (False, "X's turn")
        else:
            return (False, "O's turn")

# Main game
if __name__ == "__main__":
    board = Board()

    print("Welcome to Tic Tac Toe game!")
    print("Valid moves are:")
    print(", ".join(Board.valid_moves))
    print()
    print(board)

    while True:
        game_over, message = board.whats_next()
        if game_over:
            print(message)
            print(board)
            break

        # show whose turn
        print(message)
        move_string = input("Enter your move: ").strip().lower()

        try:
            board.move(move_string)
            print()
            print(board)
        except TictactoeException as e:
            print(f"Error: {e.message}")
            print("Try again.\n")