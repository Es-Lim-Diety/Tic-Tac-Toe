import pytest
from project import get_winner, is_board_full, is_valid_move, block_winning_move, make_winning_move

def test_get_move():
    board = [
        ['X', None, None],
        [None, 'X', None],
        [None, None, 'X'],
    ]
    assert get_winner(board) == 'X'

    board = [
        [None, None, None],
        [None, None, None],
        [None, None, None],
    ]
    assert get_winner(board) == None

    board = [
        [None, 'X', None],
        [None, None, None],
        [None, 'X', None],
    ]
    assert get_winner(board) == None



def test_is_board_full():
    board = [
        [None, None, None],
        [None, None, None],
        [None, None, None],
    ]
    assert is_board_full(board) == False

    board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        ['X', 'O', 'X'],
    ]
    assert is_board_full(board) == True

    board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        ['X', 'O', None],
    ]
    assert is_board_full(board) == False



def test_is_valid_move():
    board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        ['X', 'O', None],
    ]
    assert is_valid_move(board, [2, 2]) == True

    board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        ['X', 'O', 'X'],
    ]
    for i in range(3):
        for j in range(3):
            assert is_valid_move(board, [i, j]) == False


def test_make_winning_move():
    board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        ['X', 'O', None],
    ]

    assert make_winning_move(board) == [2, 2]

def test_block_winning_move():
    board = [
        ['O', 'X', 'O'],
        ['X', 'O', 'X'],
        ['O', 'X', None],
    ]

    assert block_winning_move(board) == [2, 2]