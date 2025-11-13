import random
import sys

class Turns():
    players = ['X', 'O']
    turns = 0

    @classmethod
    def get_turn(cls):
        turn = cls.players[cls.turns%2]
        cls.turns += 1
        return turn

# there will be 3 difficulty levels
ai_difficulty = list(range(4))

def main():

    if len(sys.argv) == 2 and int(sys.argv[1]) in ai_difficulty:
        active_ai = int(sys.argv[1])
        Turns.turns = 1
    elif len(sys.argv) == 1:
        active_ai = 0
    else:
        sys.exit('usage: python project.py / python project.py ai_difficulty')
    # Create a new board
    board = new_board()
    # Loop through turns
    while True:
        current_player = Turns.get_turn()

        # print current state of the board
        render(board)

        # get current player move
        move_coords = None
        while True:
            move_coords = get_move(board, active_ai, current_player)
            # validate player move
            if is_valid_move(board, move_coords):
                break
            else:
                print("Invalid, try again")


        # make move by updating the board
        board = make_move(board, move_coords, current_player)

        # look for winner
        winner = get_winner(board)

        # if there's a winner, print winner and exit loop
        if winner is not None:
            render(board)
            print(f"Winner is {winner}!!!")
            break

        # if there's no winner and the board is full, exit loop
        if is_board_full(board):
            render(board)
            print("It's a draw")
            break



def new_board():
    board = []
    for _ in range(3):
        row = []
        for _ in range(3):
            row.append(None)
        board.append(row)
    return board



def render(board):
    # print column indices
    print(" 0  1  2")

    # print row
    for i in range(3):
        print(i, '|', end='', sep='')

        # print column
        for j in range(3):
            if board[i][j] == None:
                print(' ', end=' ')
            else:
                print(board[i][j], end=' ')
            if j == 2:
                print('|', end='')
        print('\n')



def get_human_move():
    # loop indefinetly trying to get player move
    while True:
        try:
            x, y = input("What's your move: [x y] ").split()
            coords = list(map(int, [x, y]))
            return coords
        except (ValueError, IndexError):
            print("usage: int[0-2] int[0-2]")
            pass



def make_move(board, coords, player):
    # make a copy of the old board to apply changes to and then return
    copy = board
    copy[coords[1]][coords[0]] = player
    return copy



def is_valid_move(board, coords):
    if 0 <= coords[1] < 3 and 0 <= coords[0] < 3:
        return board[coords[1]][coords[0]] == None
    else:
        return False



def get_winner(board):
    lines = get_lines()
    # check if any of these lines are all X's or all O's
    for line in lines:
        players = set()
        for index in line:
            players.add(board[index[0]][index[1]])

        # running winner detection logic
        if len(players) == 1 and not None in players:
            if 'X' in players:
                return 'X'
            else: return 'O'
    return None



def get_lines():
    # define a list of indexes that form lines on the board
    lines = []
    # horizontal lines
    for i in range(3):
        line = []
        for j in range(3):
            line.append([i, j])
        lines.append(line)

    i, j = 0, 0
    # vertical lines
    for i in range(3):
        line = []
        for j in range(3):
            line.append([j, i])
        lines.append(line)

    # diagonals
    i = 0
    line = []
    for i in range(3):
        line.append([i, i])
    lines.append(line)
    lines.append([[2, 0], [1, 1], [0, 2]])

    return lines



def is_board_full(board):
    # assume the board is full
    is_full = True
    for i in range(3):
        for j in range(3):
            if board[i][j] == None:
                # change assumption if an empty field is found
                is_full = False
    return is_full



def get_move(board, active_ai, turn):
    # initialize a list of valid moves left on the board
    valid_moves = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == None:
                # append the coordinates in [x, y] format
                valid_moves.append([j, i])

    # check if it's ai's turn to make a move
    if active_ai and turn == 'X':
        # capitalize on win opportunity
        if not make_winning_move(board) == None and active_ai >= 2:
            return make_winning_move(board)
        # block a opponent making a line
        if not block_winning_move(board) == None and active_ai == 3:
            return block_winning_move(board)
        # place a random move in the event that there is not opportunities to win or lose
        return random.choice(valid_moves)

    else: return get_human_move()



def make_winning_move(board):
    lines = get_lines()
    # check for opportunites to win
    for line in lines:
        players = list()
        for index in line:
            players.append(board[index[0]][index[1]])

        # capitalize on the opportunity to win by returning the coordinates of the empty spot
        if not 'O' in players and players.count(None) == 1:
            for index in line:
                if board[index[0]][index[1]] == None:
                      # return coordinates in [x, y] format
                      return [index[1], index[0]]
    # return none when there's no winning opportunity
    return None



def block_winning_move(board):
    lines = get_lines()
    # check for opportunites to win
    for line in lines:
        players = list()
        for index in line:
            players.append(board[index[0]][index[1]])

        # block opponent't opportunity to win
        if not 'X' in players and players.count(None) == 1:
            for index in line:
                if board[index[0]][index[1]] == None:
                    # return coordinates in [x, y] format
                    return [index[1], index[0]]
    # return none when there's no blocking opportunity
    return None



if __name__ == '__main__':
    main()