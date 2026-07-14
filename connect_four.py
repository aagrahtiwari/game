import streamlit as st
import math

ROWS = 6
COLS = 7

def create_board():
    return [[''] * COLS for _ in range(ROWS)]

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def is_valid_location(board, col):
    return board[0][col] == ''

def get_next_open_row(board, col):
    for r in range(ROWS-1, -1, -1):
        if board[r][col] == '':
            return r
    return None

def check_winner(board, piece):
    # Check horizontal locations for win
    for c in range(COLS-3):
        for r in range(ROWS):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                return True

    # Check vertical locations for win
    for c in range(COLS):
        for r in range(ROWS-3):
            if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                return True

    # Check positively sloped diaganols
    for c in range(COLS-3):
        for r in range(ROWS-3):
            if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                return True

    # Check negatively sloped diaganols
    for c in range(COLS-3):
        for r in range(3, ROWS):
            if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                return True
    return False

def is_terminal_node(board):
    return check_winner(board, 'R') or check_winner(board, 'Y') or len(get_valid_locations(board)) == 0

def get_valid_locations(board):
    valid_locations = []
    for col in range(COLS):
        if is_valid_location(board, col):
            valid_locations.append(col)
    return valid_locations

def evaluate_window(window, piece):
    score = 0
    opp_piece = 'R' if piece == 'Y' else 'Y'

    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count('') == 1:
        score += 5
    elif window.count(piece) == 2 and window.count('') == 2:
        score += 2

    if window.count(opp_piece) == 3 and window.count('') == 1:
        score -= 4

    return score

def score_position(board, piece):
    score = 0

    # Score center column
    center_array = [board[r][COLS//2] for r in range(ROWS)]
    center_count = center_array.count(piece)
    score += center_count * 3

    # Score Horizontal
    for r in range(ROWS):
        row_array = board[r]
        for c in range(COLS-3):
            window = row_array[c:c+4]
            score += evaluate_window(window, piece)

    # Score Vertical
    for c in range(COLS):
        col_array = [board[r][c] for r in range(ROWS)]
        for r in range(ROWS-3):
            window = col_array[r:r+4]
            score += evaluate_window(window, piece)

    # Score positive sloped diagonal
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+i][c+i] for i in range(4)]
            score += evaluate_window(window, piece)

    # Score negative sloped diagonal
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+3-i][c+i] for i in range(4)]
            score += evaluate_window(window, piece)

    return score

def minimax_c4(board, depth, alpha, beta, maximizingPlayer):
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)
    
    if depth == 0 or is_terminal:
        if is_terminal:
            if check_winner(board, 'Y'):
                return (None, 100000000000000)
            elif check_winner(board, 'R'):
                return (None, -100000000000000)
            else: # Game is over, no more valid moves
                return (None, 0)
        else: # Depth is zero
            return (None, score_position(board, 'Y'))
            
    if maximizingPlayer:
        value = -math.inf
        column = valid_locations[0]
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = [r[:] for r in board]
            drop_piece(b_copy, row, col, 'Y')
            new_score = minimax_c4(b_copy, depth-1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                column = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return column, value
    else: # Minimizing player
        value = math.inf
        column = valid_locations[0]
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = [r[:] for r in board]
            drop_piece(b_copy, row, col, 'R')
            new_score = minimax_c4(b_copy, depth-1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                column = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return column, value

def reset_game_c4():
    st.session_state.c4_board = create_board()
    st.session_state.c4_turn = 'R'
    st.session_state.c4_winner = None

def make_move_c4(col, opponent_type):
    if st.session_state.c4_winner is None and is_valid_location(st.session_state.c4_board, col):
        row = get_next_open_row(st.session_state.c4_board, col)
        drop_piece(st.session_state.c4_board, row, col, st.session_state.c4_turn)
        
        if check_winner(st.session_state.c4_board, st.session_state.c4_turn):
            st.session_state.c4_winner = st.session_state.c4_turn
        elif len(get_valid_locations(st.session_state.c4_board)) == 0:
            st.session_state.c4_winner = 'Draw'
        else:
            st.session_state.c4_turn = 'Y' if st.session_state.c4_turn == 'R' else 'R'
            
            if opponent_type == 'AI' and st.session_state.c4_turn == 'Y':
                # AI move
                col, _ = minimax_c4(st.session_state.c4_board, 4, -math.inf, math.inf, True)
                if col is not None:
                    row = get_next_open_row(st.session_state.c4_board, col)
                    drop_piece(st.session_state.c4_board, row, col, 'Y')
                    
                    if check_winner(st.session_state.c4_board, 'Y'):
                        st.session_state.c4_winner = 'Y'
                    elif len(get_valid_locations(st.session_state.c4_board)) == 0:
                        st.session_state.c4_winner = 'Draw'
                    else:
                        st.session_state.c4_turn = 'R'

def render_connect_four(opponent_type):
    st.title("Connect Four")
    
    if 'c4_board' not in st.session_state:
        reset_game_c4()

    board = st.session_state.c4_board
    winner = st.session_state.c4_winner
    
    # Render column buttons
    cols = st.columns(COLS)
    for c in range(COLS):
        with cols[c]:
            if st.button(f"⬇️", key=f"c4_col_{c}", disabled=(winner is not None or not is_valid_location(board, c))):
                make_move_c4(c, opponent_type)
                st.rerun()
                
    # Render board using emojis for styling
    st.markdown("""
        <style>
        .c4-board {
            background-color: #1e3a8a;
            padding: 10px;
            border-radius: 10px;
            display: inline-block;
            margin: 0 auto;
        }
        .c4-row {
            display: flex;
            justify-content: center;
        }
        .c4-cell {
            width: 50px;
            height: 50px;
            background-color: #ffffff;
            border-radius: 50%;
            margin: 5px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: inset 0 3px 6px rgba(0,0,0,0.4);
        }
        .c4-cell.R { background-color: #ef4444; }
        .c4-cell.Y { background-color: #eab308; }
        </style>
    """, unsafe_allow_html=True)
    
    html = '<div style="text-align: center;"><div class="c4-board">'
    for r in range(ROWS):
        html += '<div class="c4-row">'
        for c in range(COLS):
            piece = board[r][c]
            cls = f"c4-cell {piece}" if piece != '' else "c4-cell"
            html += f'<div class="{cls}"></div>'
        html += '</div>'
    html += '</div></div>'
    
    st.markdown(html, unsafe_allow_html=True)

    if winner:
        if winner == 'Draw':
            st.markdown('<p class="win-text">It\'s a Draw!</p>', unsafe_allow_html=True)
        else:
            player_name = "Red" if winner == 'R' else "Yellow"
            st.markdown(f'<p class="win-text" style="color: {"#ef4444" if winner == "R" else "#eab308"}">{player_name} Wins!</p>', unsafe_allow_html=True)
        
        if st.button("Play Again", key="c4_reset"):
            reset_game_c4()
            st.rerun()
    else:
        current = "Red" if st.session_state.c4_turn == 'R' else "Yellow"
        st.subheader(f"Current Turn: {current}")
