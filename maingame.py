import streamlit as st
import random
import string
from gamelist import All

def word():
    game_list = list(All.keys())
    pick_list = random.choice(game_list)
    topic_pick = All[pick_list]
    word_list = list(topic_pick.keys())
    pick_word = random.choice(word_list)
    mean = topic_pick[pick_word]
  
    return pick_list, mean, pick_word

def check(guess):
    if guess.isdigit() or len(guess) != 1 or not guess.isalnum():
        return False
    return True

def change(long, gues, ans):
    list_gues = list(gues)
    list_ans = list(ans)
    for inx, wod in enumerate(list_gues):
        for inx2, wod2 in enumerate(list_ans):
            if wod == wod2:
                long[inx2] = wod
    return long

def play():
    st.title("🎮 Welcome to the Guessing Word game!")

    if "game_started" not in st.session_state:
        st.session_state.game_started = False

    if not st.session_state.game_started:
        st.info("Nhấn nút bên dưới để bắt đầu giải mã từ vựng nhé!")
        
        if st.button("🚀 Start Game"):
            st.session_state.game_started = True
            st.rerun() # Tải lại trang để giấu nút Start và hiện giao diện game

    else:
        if "random_word" not in st.session_state:
            chu_de, goi_y, tu_bi_mat = word()
            st.session_state.topic = chu_de
            st.session_state.hint = goi_y
            st.session_state.random_word = tu_bi_mat
            st.session_state.a = list("_" * len(tu_bi_mat))
            st.session_state.game_over = False

        st.write(f"**Topic:** {st.session_state.topic.upper()}")
        st.write(f"**Hint:** {st.session_state.hint}")
        st.header(" ".join(st.session_state.a))

        if not st.session_state.game_over:
            with st.form("my_form", clear_on_submit=True):
                user_guess = st.text_input("Enter a letter (or 'q' to quit):").lower()
                submitted = st.form_submit_button("Guess")

            if submitted and user_guess:
                if user_guess == "q":
                    st.error(f"Game Over. The Answer was: {st.session_state.random_word}")
                    st.session_state.game_over = True
                    st.rerun()
                    
                elif not check(user_guess):
                    st.warning("Must be a single letter!")
                    
                else:
                    st.session_state.a = change(st.session_state.a, user_guess, st.session_state.random_word)
                    st.rerun()

        if "".join(st.session_state.a) == st.session_state.random_word and not st.session_state.game_over:
            st.success("🎉 YOU WIN !!!")
            st.balloons()
            st.session_state.game_over = True

        if st.session_state.game_over:
            if st.button("🔄 Play Again"):
                del st.session_state.random_word
                st.rerun()
if __name__ == "__main__":
    play()
