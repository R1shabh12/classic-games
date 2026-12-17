import unittest
from main import *

class Games(unittest.TestCase):
    def test_tictactoe(self): self.assertEqual(winner(list('XXXOO....')),'X')
    def test_snake(self):
        self.assertEqual(snake_step([(1,1),(0,1)],(1,0),(2,1),4),[(2,1),(1,1),(0,1)])
        self.assertIsNone(snake_step([(0,0)],(-1,0),(2,1),4))
    def test_mines(self): self.assertEqual(set(adjacent(0,5)),{1,5,6})
    def test_sudoku(self):
        b=list(map(int,PUZZLE)); self.assertTrue(valid_sudoku(b)); b[2]=5; self.assertFalse(valid_sudoku(b))
