# Classic Games

Four small terminal games in Python: tic-tac-toe, Snake, Minesweeper, and Sudoku. No packages or graphical interface are needed.

## Play

Run these commands from the project folder with Python 3:

```sh
python main.py tictactoe
python main.py snake
python main.py mines
python main.py sudoku
```

| Game | Controls |
| --- | --- |
| Tic-tac-toe | Two players share the keyboard. Pick a square from 1 to 9 in reading order. |
| Snake | Enter `w`, `a`, `s`, or `d` to move one square at a time. |
| Minesweeper | Pick a square from 1 to 25 in reading order. The number shows neighboring mines. |
| Sudoku | Enter row, column, and value separated by spaces. Use 0 to clear an editable square. |

Type `q` to quit. Snake is turn-based, Minesweeper reveals one square per move, and Sudoku uses one fixed puzzle.

## Tests

```sh
python -m unittest discover -s tests
```
