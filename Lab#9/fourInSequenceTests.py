#Zach Brower
#Lab 9
#Making assertion checks for fourInSequence assignment


import random
import sys


def main():
    """The main function for the game. The primary gameplay loop is located here.
    """
    
    # DEBUGGING/ TESTING
    # "." "X" "O"
    # player 1 = X, 2 = O
    testBoard = [[".", ".", ".", ".", ".", ".", "."],
                 [".", ".", ".", ".", ".", ".", "."],
                 [".", ".", ".", ".", ".", ".", "."],
                 [".", ".", ".", ".", ".", ".", "."],
                 [".", ".", ".", ".", ".", ".", "."],
                 [".", ".", ".", ".", ".", ".", "."]]
    
    # print(checkWinner(testBoard, 1))
    # sys.exit()



from fourInSequence import checkForNextMoveWin
def test_checkForNextMoveWin():
    board = [
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."]
        ]
    assert checkForNextMoveWin(board, 1) == 2
    








from fourInSequence import checkAdjacent
def test_checkAdjacent():
    board = [
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."]
        ]
    adjacent = checkAdjacent(board, 1)
    assert 0 <= adjacent < len(board[0])







from fourInSequence import checkDraw
def test_checkDraw():
    board = [
        ["O", "X", "O", "X", "O", "X", "O"],
        ["X", "O", "O", "X", "O", "O", "X"],
        ["O", "X", "X", "O", "X", "X", "O"],
        ["X", "X", "O", "X", "O", "O", "X"],
        ["O", "O", "X", "O", "O", "X", "O"],
        ["X", "X", "O", "X", "X", "O", "X"]
        ]
    assert checkDraw(board) == True








from fourInSequence import checkWinner
def test_checkWinner():
    board = [
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", "."],
        [".", ".", "X", ".", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."],
        [".", ".", "X", "O", ".", ".", "."]
        ]
    assert checkWinner(board, 1) == True