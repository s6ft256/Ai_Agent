import streamlit as st
import random

st.set_page_config(page_title="🎯 Number Guessing Game", page_icon="🎯", layout="centered")
st.title("🎯 Number Guessing Game")
st.write("I'm thinking of a number between 1 and 100.")

# Mobile-friendly instructions
st.markdown("<div style='text-align:center;font-size:18px;'>Play on your phone! Use the on-screen keyboard below to enter your guess.</div>", unsafe_allow_html=True)

if 'secret_number' not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.max_attempts = 10
    st.session_state.game_over = False
    st.session_state.result = ""

st.write(f"You have {st.session_state.max_attempts - st.session_state.attempts} attempts left.")


# Use text_input for better mobile keyboard support
if not st.session_state.game_over:
    guess_str = st.text_input("Enter your guess:", value="", max_chars=3, help="Type a number between 1 and 100")
    guess_btn = st.button("Guess", use_container_width=True)
    if guess_btn and guess_str.isdigit():
        guess = int(guess_str)
        if 1 <= guess <= 100:
            st.session_state.attempts += 1
            if guess == st.session_state.secret_number:
                st.session_state.result = f"🎉 Congratulations! You guessed the number in {st.session_state.attempts} attempts!"
                st.session_state.game_over = True
            elif guess < st.session_state.secret_number:
                st.session_state.result = "📈 Too low! Try a higher number."
            else:
                st.session_state.result = "📉 Too high! Try a lower number."
            if st.session_state.attempts == st.session_state.max_attempts and guess != st.session_state.secret_number:
                st.session_state.result = f"💔 Game Over! The secret number was {st.session_state.secret_number}."
                st.session_state.game_over = True
        else:
            st.session_state.result = "⚠️ Enter a number between 1 and 100."
    elif guess_btn:
        st.session_state.result = "❌ Please enter a valid number."
    st.write(st.session_state.result)
else:
    st.write(st.session_state.result)
    if st.button("Play Again", use_container_width=True):
        st.session_state.secret_number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.session_state.result = ""
        st.experimental_rerun()

st.write("Thanks for playing! 👋")
