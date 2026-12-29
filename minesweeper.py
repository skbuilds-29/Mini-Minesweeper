import streamlit as st
import time
import random

def not_mine(board, row, col):
    if board[row][col] <0:
        return False
    return True
def count_mines(board, row, col):
    if not_mine(board, row, col)==False:
        return -1
    count = 0
    for r in range(row-1, row +2):
        for c in range(col-1, col+2):
            if 0<=r<len(board) and 0<=c<len(board[0]):
                if not_mine(board, r, c)==False:
                        count+=1
    return count
def count_flags(board, row, col):
    count = 0
    for r in range(row-1, row+2):
        for c in range(col - 1, col+2):
            if 0<=r<6 and 0<=c<9:
                if board[r][c]=="⛳":
                    count+=1
    return count
def create_mines(board):
    while count_totalmines(board)<9:
        row = random.randint(0,5)
        col = random.randint(0,8)
        if not_mine(board, row, col) and not_firstclick(board, row, col):
            board[row][col] = -1
            st.session_state.minecoords.append((row,col))
def count_totalmines(board):
    count = 0
    for r in range(len(board)):
        for c in range(len(board[0])):
            if not_mine(board, r, c)==False:
                count+=1
    return count
def not_firstclick(board, row, col):
    for r in range(st.session_state.firstclick[0]-1, st.session_state.firstclick[0]+2):
        for c in range(st.session_state.firstclick[1]-1,st.session_state.firstclick[1] +2):
            if 0<=r<len(board) and 0<=c<len(board[0]):
                if (r,c) == (row, col):
                    return False
    return True
def create_numsboard(board):
    for r in range(6):
        for c in range(9):
            board[r][c] = count_mines(board, r, c)
def create_displayboard(display_board):
    for r in range(6):
        display_board.append(["🟩"]*9)
def new_game():
    st.session_state.board = []
    st.session_state.minecoords = []
    st.session_state.display_board = []
    st.session_state.mineclicked=False
    st.session_state.gameover=False
    st.session_state.gamestarted=False
    for x in range(6):
        st.session_state.board.append([0]*9)
    create_displayboard(st.session_state.display_board)
def start_game():
    st.session_state.gamestarted=True
    create_mines(st.session_state.board)
    create_numsboard(st.session_state.board)
    st.session_state.start_time = time.time()
def display_help(row,col):
    if st.session_state.board[row][col]>0:
        x = ""
        if st.session_state.board[row][col]==1:
            x=":blue[**1**]"
        if st.session_state.board[row][col]==2:
            x=":green[**2**]"
        if st.session_state.board[row][col]==3:
            x=":red[**3**]"
        if st.session_state.board[row][col]==4:
            x=":violet[**4**]"
        if st.session_state.board[row][col]==5:
            x=":orange[**5**]"
        if st.session_state.board[row][col]==6:
            x=':color[**6**]{foreground="#00CED1"}'
        if st.session_state.board[row][col]==7:
            x=":gray[**7**]"
        if st.session_state.board[row][col]==8:
            x=":primary[**8**]"
        return x
    if st.session_state.board[row][col]==0:
        return "🏼"
    else:
        st.session_state.mineclicked=True
        return "💥"
def reveal_mines(coords):
    for r,c in coords:
        if st.session_state.display_board[r][c]!= "💥":
            st.session_state.display_board[r][c]="💥"
            return True
    return False
@st.fragment(run_every= None if st.session_state.get("gameover",False) else 1)
def show_timer():
    st.write(get_time())
def get_time():
    if not st.session_state.gamestarted:
        return "00:00"
    elapsed = int(time.time()-st.session_state.start_time)
    return f'{elapsed//60:02d}:{elapsed%60:02d}'
def click(r,c):
    if st.session_state.gameover or (st.session_state.display_board[r][c]=="🏼"):
        return
    if st.session_state.display_board[r][c]!="🟩" and st.session_state.display_board[r][c]!="⛳":
        if st.session_state.board[r][c]==count_flags(st.session_state.display_board, r, c) and st.session_state.mode!="🚩":
            for row in range(r-1,r+2):
                for col in range(c-1,c+2):
                    if row<6 and row>=0 and col<9 and col>=0:
                        if st.session_state.display_board[row][col]=="🟩":
                            click_help(row,col)
    else:
        click_help(r,c)
def click_help(r,c):
    if st.session_state.mode=="🚩":
        if st.session_state.display_board[r][c]=="⛳":
            st.session_state.display_board[r][c]="🟩"
        else:
            st.session_state.display_board[r][c]="⛳"
    else:
        if st.session_state.gamestarted==False:
            st.session_state.firstclick=r,c
            start_game()
        checknearby(r,c)
    if st.session_state.mineclicked or only_mines(st.session_state.display_board):
        st.session_state.gameover=True
def checknearby(r,c):
    if r>=6 or r<0 or c>=9 or c<0:
        return
    if st.session_state.display_board[r][c]!="🟩" and st.session_state.display_board[r][c]!="⛳":
        return
    st.session_state.display_board[r][c]=display_help(r,c)
    if display_help(r,c)=="🏼":
        for r1 in range(r-1,r+2):
            for c1 in range(c-1,c+2):
                checknearby(r1, c1)
def only_mines(board):
    count = 0
    for r in range(6):
        for c in range(9):
            if board[r][c]=="⛳" or board[r][c]=="🟩":
                count+=1
    if count==len(st.session_state.minecoords):
        return True
    return False
if "board" not in st.session_state:
    st.session_state.board = []
if "display_board" not in st.session_state:
    st.session_state.display_board = []
    new_game()
if "mineclicked" not in st.session_state:
    st.session_state.mineclicked=False
if "minecoords" not in st.session_state:
    st.session_state.minecoords = []
st.set_page_config(layout="wide")
st.title("Play Minesweeper!")
board_col, controls_col = st.columns([3,1], gap = "large")
if st.session_state.mineclicked:
    st.error("You clicked a mine! Restart to play again!")
elif only_mines(st.session_state.display_board):
    st.success("You Win! It took you " +get_time())
with controls_col:
    st.segmented_control("Mode", ["⛏️","🚩"], default="⛏️", key="mode")
    if st.session_state.gameover:
        st.write(get_time())
    else:
        show_timer()
def show_board():
    if st.session_state.mineclicked:
        reveal_mines(st.session_state.minecoords)
    with board_col:
        box_cols = st.columns(9, gap = "small")
        for col in range(9):
            with box_cols[col]:
                for row in range(6):
                    st.button(st.session_state.display_board[row][col], key= f'display_board{row}{col}',use_container_width=True, on_click = click, args = (row,col),)
show_board()
if st.button("Restart"):
    new_game()
    st.rerun()
if st.session_state.mineclicked and reveal_mines(st.session_state.minecoords):
    time.sleep(0.2)
    st.rerun()
