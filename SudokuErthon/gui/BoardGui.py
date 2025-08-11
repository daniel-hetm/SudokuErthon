from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
import numpy as np

class BoardGui(BoxLayout):
    def __init__(self, sudoku_board, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.sudoku_board = sudoku_board
        self.cells = []

        # Sudoku grid (9x9)
        grid = GridLayout(cols=9, rows=9, spacing=2, size_hint=(1, 0.9))
        for r in range(9):
            row_cells = []
            for c in range(9):
                val = "" if sudoku_board[r][c] == 0 else str(sudoku_board[r][c])
                cell = TextInput(
                    text=val,
                    multiline=False,
                    halign="center",
                    font_size=24,
                    input_filter='int'
                )
                grid.add_widget(cell)
                row_cells.append(cell)
            self.cells.append(row_cells)
        self.add_widget(grid)

        # Control buttons
        btn_row = BoxLayout(size_hint=(1, 0.1))
        check_btn = Button(text="Check")
        reset_btn = Button(text="Reset")
        btn_row.add_widget(check_btn)
        btn_row.add_widget(reset_btn)
        self.add_widget(btn_row)

class SudokuApp(App):
    def build(self):
        test_board_9 = np.array([
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ])
        return BoardGui(test_board_9)

if __name__ == "__main__":
    SudokuApp().run()