import streamlit as st
import math
import copy

def check_winner(board):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # cols
        [0, 4, 8], [2, 4, 6]             # diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] != '' and board[condition[0]] == board[condition[1]] == board[condition[2]]:
            return board[condition[0]]
    if '' not in board:
        return 'Draw'
    return None

def minimax(board, depth, is_maximizing):
    result = check_winner(board)
    if result == 'O':
        return 1
    elif result == 'X':
        return -1
    elif result == 'Draw':
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == '':
                board[i] = 'O'
                score = minimax(board, depth + 1, False)
                board[i] = ''
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == '':
                board[i] = 'X'
                score = minimax(board, depth + 1, True)
                board[i] = ''
                best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == '':
            board[i] = 'O'
            score = minimax(board, 0, False)
            board[i] = ''
            if score > best_score:
                best_score = score
                move = i
    return move

def reset_game():
    st.session_state.t3_board = [''] * 9
    st.session_state.t3_turn = 'X'
    st.session_state.t3_winner = None

def make_move(idx, opponent_type):
    if st.session_state.t3_board[idx] == '' and st.session_state.t3_winner is None:
        # Player move
        st.session_state.t3_board[idx] = st.session_state.t3_turn
        st.session_state.t3_winner = check_winner(st.session_state.t3_board)
        
        if st.session_state.t3_winner is None:
            # Change turn
            st.session_state.t3_turn = 'O' if st.session_state.t3_turn == 'X' else 'X'
            
            # AI Move
            if opponent_type == 'AI' and st.session_state.t3_turn == 'O':
                best_move = get_best_move(st.session_state.t3_board)
                if best_move != -1:
                    st.session_state.t3_board[best_move] = 'O'
                    st.session_state.t3_winner = check_winner(st.session_state.t3_board)
                    st.session_state.t3_turn = 'X'

def render_tic_tac_toe(opponent_type):
    st.title("Tic Tac Toe (3x3)")
    
    if 't3_board' not in st.session_state:
        reset_game()

    board = st.session_state.t3_board
    winner = st.session_state.t3_winner
    
    col1, col2, col3 = st.columns([1, 1, 1])
    cols = [col1, col2, col3, col1, col2, col3, col1, col2, col3]

    st.markdown('<div class="board-container">', unsafe_allow_html=True)
    for i in range(9):
        with cols[i]:
            if st.button(board[i] if board[i] != '' else ' ', key=f"t3_{i}", disabled=(winner is not None or board[i] != '')):
                make_move(i, opponent_type)
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    if winner:
        if winner == 'Draw':
            st.markdown('<p class="win-text">It\'s a Draw!</p>', unsafe_allow_html=True)
        else:
            st.markdown(f'<p class="win-text">Player {winner} Wins!</p>', unsafe_allow_html=True)
        
        if st.button("Play Again", key="t3_reset"):
            reset_game()
            st.rerun()
    else:
        st.subheader(f"Current Turn: Player {st.session_state.t3_turn}")
