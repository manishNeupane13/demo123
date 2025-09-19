#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jan 18 14:30:21 2019

@author: szczurpi

Machine Problem 2
Gen-Tic-Tac-Toe Minimax Search with alpha/beta pruning
"""

import numpy as np
import random
import math




def print_intro():
    """
    Prints introductory information about the project,
    including course title, project name, semester, and author.
    """
    print('Artificial Intelligence')
    print('MP2: MinMax for TIC TAC TOE')
    print('SEMESTER: FALL SEM, 2025')
    print('NAME: MANISH NEUPANE')
    print()

class GenGameBoard:
    def __init__(self, boardSize):
        self.boardSize = boardSize
        self.marks = np.empty((boardSize, boardSize), dtype='str')
        self.marks[:, :] = ' '

    def printBoard(self):
        print(' ', end='')
        for j in range(self.boardSize):
            print(" " + str(j+1), end='')
        print("")
        for i in range(self.boardSize):
            print(" ", end='')
            for j in range(self.boardSize):
                print("--", end='')
            print("-")
            print(i+1, end='')
            for j in range(self.boardSize):
                print("|" + self.marks[i][j], end='')
            print("|")
        print(" ", end='')
        for j in range(self.boardSize):
            print("--", end='')
        print("-")

    def makeMove(self, row, col, mark):
        possible = False
        if row == -1 and col == -1:
            return False

        row = row - 1
        col = col - 1

        if row < 0 or row >= self.boardSize or col < 0 or col >= self.boardSize:
            print("Not a valid row or column!")
            return False

        if self.marks[row][col] == ' ':
            self.marks[row][col] = mark
            possible = True

        if not possible and mark == 'X':
            print("\nThis position is already taken!")

        return possible

    def checkWin(self, mark):
        won = False

        # Check rows
        for i in range(self.boardSize):
            won = True
            for j in range(self.boardSize):
                if self.marks[i][j] != mark:
                    won = False
                    break
            if won:
                return True

        # Check columns
        for i in range(self.boardSize):
            won = True
            for j in range(self.boardSize):
                if self.marks[j][i] != mark:
                    won = False
                    break
            if won:
                return True

        # Check diagonal (top-left to bottom-right)
        won = True
        for i in range(self.boardSize):
            if self.marks[i][i] != mark:
                won = False
                break
        if won:
            return True

        # Check diagonal (top-right to bottom-left)
        won = True
        for i in range(self.boardSize):
            if self.marks[i][self.boardSize - 1 - i] != mark:
                won = False
                break
        if won:
            return True

        return False

    def noMoreMoves(self):
        return (self.marks != ' ').all()

    def is_terminal(self):
        return self.checkWin('X') or self.checkWin('O') or self.noMoreMoves()

    def get_utility(self):
        if self.checkWin('X'):
            return -1
        elif self.checkWin('O'):
            return 1
        else:
            return 0

    def get_actions(self):
        return np.argwhere(self.marks == ' ')
    
    def max_value(self, alpha, beta):
        # Terminal state check
        if self.is_terminal():
            return self.get_utility(), None

        max_eval = -math.inf
        best_move = None

        for move in self.get_actions():
            row, col = move
            self.marks[row][col] = 'O'  # Computer makes move
            eval, _ = self.min_value(alpha, beta)  # Recurse to minimizing player
            self.marks[row][col] = ' '  # Undo move

            if eval > max_eval:
                max_eval = eval
                best_move = (row, col)

            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # Prune remaining branches

        return max_eval, best_move


    def min_value(self, alpha, beta):
        # Terminal state check
        if self.is_terminal():
            return self.get_utility(), None

        min_eval = math.inf
        best_move = None

        for move in self.get_actions():
            row, col = move
            self.marks[row][col] = 'X'  # Human makes move
            eval, _ = self.max_value(alpha, beta)  # Recurse to maximizing player
            self.marks[row][col] = ' '  # Undo move

            if eval < min_eval:
                min_eval = eval
                best_move = (row, col)

            beta = min(beta, eval)
            if beta <= alpha:
                break  # Prune remaining branches

        return min_eval, best_move

    def makeCompMove(self):
        _, best_move = self.max_value(-math.inf, math.inf)  # Computer is the maximizer
        if best_move is not None:
            row, col = best_move
            self.makeMove(row + 1, col + 1, 'O')  # Adjust for 1-based indexing if needed
            print("Computer chose:", row + 1, ",", col + 1)
        else:
            print("No possible moves for computer.")

    # def minimax(self, is_maximizing, alpha, beta):
    #     if self.is_terminal():
    #         return self.get_utility(), None

    #     best_move = None
    #     if is_maximizing:
    #         max_eval = -math.inf
    #         for move in self.get_actions():
    #             row, col = move
    #             self.marks[row][col] = 'O'
    #             eval, _ = self.minimax(False, alpha, beta)
    #             self.marks[row][col] = ' '
    #             if eval > max_eval:
    #                 max_eval = eval
    #                 best_move = (row, col)
    #             alpha = max(alpha, eval)
    #             if beta <= alpha:
    #                 break
    #         return max_eval, best_move
    #     else:
    #         min_eval = math.inf
    #         for move in self.get_actions():
    #             row, col = move
    #             self.marks[row][col] = 'X'
    #             eval, _ = self.minimax(True, alpha, beta)
    #             self.marks[row][col] = ' '
    #             if eval < min_eval:
    #                 min_eval = eval
    #                 best_move = (row, col)
    #             beta = min(beta, eval)
    #             if beta <= alpha:
    #                 break
    #         return min_eval, best_move

    # def makeCompMove(self):
    #     _, best_move = self.minimax(True, -math.inf, math.inf)
    #     if best_move is not None:
    #         row, col = best_move
    #         self.makeMove(row + 1, col + 1, 'O')
    #         print("Computer chose:", row + 1, ",", col + 1)
    #     else:
    #         print("No possible moves for computer.")



# Main Game Loop
print_intro()

LOST = 0
WON = 1
DRAW = 2

boardSize = int(input("Please enter the size of the board n (e.g. n=3,4,5,...): "))
board = GenGameBoard(boardSize)
board.printBoard()

while True:
    # Player's Move
    row, col = -1, -1
    while not board.makeMove(row, col, 'X'):
        print("Player's Move")
        try:
            row, col = input("Choose your move (row, column): ").split(',')
            row = int(row)
            col = int(col)
        except:
            print("Invalid input. Please enter as: row,column")
            row, col = -1, -1

    board.printBoard()

    if board.checkWin('X'):
        result = WON
        break
    elif board.noMoreMoves():
        result = DRAW
        break

    # Computer's Move
    board.makeCompMove()
    board.printBoard()

    if board.checkWin('O'):
        result = LOST
        break
    elif board.noMoreMoves():
        result = DRAW
        break

print("GAME OVER")
if result == WON:
    print("You Won!")
elif result == LOST:
    print("You Lost!")
else:
    print("It was a draw!")
