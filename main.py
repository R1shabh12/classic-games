import argparse
import random


def winner(board):
    for a,b,c in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]:
        if board[a] != '.' and board[a] == board[b] == board[c]: return board[a]
    return None


def show(board, size):
    for i in range(0,len(board),size): print(' '.join(map(str,board[i:i+size])))


def tictactoe():
    board=['.']*9; player='X'
    while True:
        show(board,3); text=input(f'{player}, choose 1-9: ')
        if text=='q': return
        if not text.isdigit() or not 1<=int(text)<=9 or board[int(text)-1]!='.': continue
        board[int(text)-1]=player
        if winner(board): show(board,3); print(player,'wins'); return
        if '.' not in board: print('Draw'); return
        player='O' if player=='X' else 'X'


def snake_step(body,direction,food,size):
    x,y=body[0]; dx,dy=direction; head=(x+dx,y+dy)
    eating=head==food; occupied=body if eating else body[:-1]
    if not (0<=head[0]<size and 0<=head[1]<size) or head in occupied: return None
    return [head]+(body if eating else body[:-1])


def snake():
    size=8; body=[(3,3),(2,3)]; food=(5,3); moves={'w':(0,-1),'a':(-1,0),'s':(0,1),'d':(1,0)}
    while True:
        board=['.']*(size*size)
        for x,y in body: board[y*size+x]='o'
        board[body[0][1]*size+body[0][0]]='O'; board[food[1]*size+food[0]]='*'; show(board,size)
        key=input('w/a/s/d: ')
        if key=='q': return
        if key not in moves: continue
        new=snake_step(body,moves[key],food,size)
        if new is None: print('Game over. Score:',len(body)-2); return
        body=new
        if body[0]==food:
            free=[(x,y) for x in range(size) for y in range(size) if (x,y) not in body]
            if not free: print('You win!'); return
            food=random.choice(free)


def adjacent(cell,size):
    row,col=divmod(cell,size)
    return [r*size+c for r in range(max(0,row-1),min(size,row+2)) for c in range(max(0,col-1),min(size,col+2)) if (r,c)!=(row,col)]


def mines():
    size=5; bombs=set(random.sample(range(25),5)); board=['?']*25
    while '?' in board:
        show(board,size); text=input('Cell 1-25: ')
        if text=='q': return
        if not text.isdigit() or not 1<=int(text)<=25: continue
        cell=int(text)-1
        if cell in bombs: print('Mine! Game over.'); return
        board[cell]=sum(n in bombs for n in adjacent(cell,size))
        if sum(x!='?' for x in board)==20: show(board,size); print('You win!'); return


PUZZLE='530070000600195000098000060800060003400803001700020006060000280000419005000080079'


def valid_sudoku(board):
    rows=[board[i:i+9] for i in range(0,81,9)]
    groups=rows+[[rows[r][c] for r in range(9)] for c in range(9)]+[[rows[r][c] for r in range(y,y+3) for c in range(x,x+3)] for y in (0,3,6) for x in (0,3,6)]
    return all(len([v for v in g if v])==len(set(v for v in g if v)) for g in groups)


def sudoku():
    board=list(map(int,PUZZLE)); fixed={i for i,v in enumerate(board) if v}
    while True:
        show([v or '.' for v in board],9); text=input('Row column value (0 clears): ')
        if text=='q': return
        try:
            r,c,v=map(int,text.split()); i=(r-1)*9+c-1
            if not (1<=r<=9 and 1<=c<=9 and 0<=v<=9) or i in fixed: continue
            old=board[i]; board[i]=v
            if not valid_sudoku(board): board[i]=old; print('Conflicting move')
            if all(board): print('Solved!'); return
        except ValueError: print('Enter three numbers')


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('game',choices=['tictactoe','snake','mines','sudoku']); args=parser.parse_args()
    try: {'tictactoe':tictactoe,'snake':snake,'mines':mines,'sudoku':sudoku}[args.game]()
    except (EOFError,KeyboardInterrupt): pass
