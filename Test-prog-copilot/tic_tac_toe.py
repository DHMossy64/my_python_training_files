#!/usr/bin/env python3
"""Tic-Tac-Toe (Noughts & Crosses)

Command-line game with an unbeatable computer opponent (minimax).

Usage:
    python tic_tac_toe.py

Controls:
    Enter a number 1-9 to place your mark. The board positions are:
      1 | 2 | 3
      4 | 5 | 6
      7 | 8 | 9
"""
import sys

EMPTY = ' '

def print_board(board):
    b = board
    print(f" {b[0]} | {b[1]} | {b[2]} ")
    print("---+---+---")
    print(f" {b[3]} | {b[4]} | {b[5]} ")
    print("---+---+---")
    print(f" {b[6]} | {b[7]} | {b[8]} ")

def available_moves(board):
    return [i for i, v in enumerate(board) if v == EMPTY]

def winner(board):
    lines = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def is_draw(board):
    return EMPTY not in board and winner(board) is None

def minimax(board, player, maximizer, depth=0):
    # player: AI mark ('X' or 'O')
    # maximizer: boolean, True when maximizing (AI's turn)
    opp = 'O' if player == 'X' else 'X'

    w = winner(board)
    if w == player:
        return 10 - depth, None
    elif w == opp:
        return depth - 10, None
    elif is_draw(board):
        return 0, None

    best_score = -999 if maximizer else 999
    best_move = None

    for move in available_moves(board):
        board[move] = player if maximizer else opp
        score, _ = minimax(board, player, not maximizer, depth+1)
        board[move] = EMPTY

        if maximizer:
            if score > best_score:
                best_score = score
                best_move = move
        else:
            if score < best_score:
                best_score = score
                best_move = move

    return best_score, best_move

def best_move_for_ai(board, ai_mark):
    _, move = minimax(board, ai_mark, True)
    return move

def human_move(board, human_mark):
    while True:
        try:
            raw = input('Enter your move (1-9): ').strip()
            if raw.lower() in ('q','quit','exit'):
                print('Goodbye!')
                sys.exit(0)
            pos = int(raw) - 1
            if pos < 0 or pos > 8:
                print('Please enter a number 1-9.')
                continue
            if board[pos] != EMPTY:
                print('That square is already taken.')
                continue
            return pos
        except ValueError:
            print('Invalid input. Enter a number 1-9.')

def choose_mark():
    while True:
        choice = input('Choose your mark (X goes first) [X/O]: ').strip().upper()
        if choice in ('X','O'):
            return choice
        print('Please enter X or O.')

def main():
    print('Tic-Tac-Toe (Noughts & Crosses)')
    human_mark = choose_mark()
    ai_mark = 'O' if human_mark == 'X' else 'X'

    board = [EMPTY] * 9

    current = 'X'  # X always goes first

    while True:
        print('\nCurrent board:')
        print_board(board)

        if winner(board) or is_draw(board):
            break

        if current == human_mark:
            print("Your turn:")
            move = human_move(board, human_mark)
            board[move] = human_mark
        else:
            print("Computer is thinking...")
            move = best_move_for_ai(board, ai_mark)
            if move is None:
                # fallback
                move = available_moves(board)[0]
            board[move] = ai_mark
            print(f'Computer plays {move+1}')

        current = 'O' if current == 'X' else 'X'

    print('\nFinal board:')
    print_board(board)
    w = winner(board)
    if w == human_mark:
        print('You win!')
    elif w == ai_mark:
        print('Computer wins!')
    else:
        print('It\'s a draw!')

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nInterrupted. Goodbye!')
