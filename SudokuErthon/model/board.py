import numpy as np

class Board:
    
    def __init__(self, size):
        self.board = np.array(size)
    def set_value(self, row, col, value):
        self.board[row][col] = value
    def get_value(self, row, col):
        return self.board[row][col]