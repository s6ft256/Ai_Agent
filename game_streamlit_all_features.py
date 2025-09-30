import streamlit as st
import random
import time
import uuid

st.set_page_config(page_title="🎯 Number Guessing Game", page_icon="🎯", layout="centered")
st.title("🎯 Number Guessing Game")

# --- Game Settings ---
if 'difficulty' not in st.session_state:
    st.session_state.difficulty = 'Medium'
if 'range_min' not in st.session_state:
    st.session_state.range_min = 1
if 'range_max' not in st.session_state:
    st.session_state.range_max = 100
if 'max_attempts' not in st.session_state:
    st.session_state.max_attempts = 10
if 'multiplayer' not in st.session_state:
    st.session_state.multiplayer = False
if 'player_names' not in st.session_state:
    st.session_state.player_names = ['Player 1', 'Player 2']
if 'current_player' not in st.session_state:
    st.session_state.current_player = 0

# --- Leaderboard ---
if 'leaderboard' not in st.session_state:
    st.session_state.leaderboard = []

# --- Score Tracking ---
if 'scores' not in st.session_state:
    st.session_state.scores = [0, 0]

# --- Timer ---
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'elapsed_time' not in st.session_state:
    st.session_state.elapsed_time = 0

# --- Game State ---
if 'secret_number' not in st.session_state:
    st.session_state.secret_number = random.randint(st.session_state.range_min, st.session_state.range_max)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.result = ""
    st.session_state.hint = ""
    st.session_state.start_time = time.time()

# --- Online Play: Session ID and Invite Link ---
query_params = st.query_params
if 'session_id' not in st.session_state:
    if 'session_id' in query_params:
        st.session_state.session_id = query_params['session_id']
    else:
        st.session_state.session_id = str(uuid.uuid4())

# Generate invite link using Streamlit's shareable URL pattern
invite_link = f"?session_id={st.session_state.session_id}"

# --- UI Controls ---
st.markdown("<div style='text-align:center;font-size:18px;'>Play on your phone! Use the on-screen keyboard below to enter your guess.</div>", unsafe_allow_html=True)

with st.expander("Game Settings", expanded=False):
    st.session_state.difficulty = st.selectbox("Difficulty", ['Easy', 'Medium', 'Hard'], index=['Easy', 'Medium', 'Hard'].index(st.session_state.difficulty))
    if st.session_state.difficulty == 'Easy':
        st.session_state.range_min, st.session_state.range_max, st.session_state.max_attempts = 1, 50, 15
    elif st.session_state.difficulty == 'Medium':
        st.session_state.range_min, st.session_state.range_max, st.session_state.max_attempts = 1, 100, 10
    else:
        st.session_state.range_min, st.session_state.range_max, st.session_state.max_attempts = 1, 200, 7
    st.session_state.multiplayer = st.checkbox("Multiplayer Mode", value=st.session_state.multiplayer)
    if st.session_state.multiplayer:
        st.session_state.player_names[0] = st.text_input("Player 1 Name", value=st.session_state.player_names[0])
        st.session_state.player_names[1] = st.text_input("Player 2 Name", value=st.session_state.player_names[1])
        st.markdown(f"**Invite a competitor:** Share this link to play together:")
        st.code(invite_link)
    st.session_state.range_min = st.number_input("Minimum Number", min_value=1, max_value=st.session_state.range_max, value=st.session_state.range_min)
    st.session_state.range_max = st.number_input("Maximum Number", min_value=st.session_state.range_min, max_value=1000, value=st.session_state.range_max)

st.write(f"Range: {st.session_state.range_min} - {st.session_state.range_max}")
st.write(f"Attempts left: {st.session_state.max_attempts - st.session_state.attempts}")
if st.session_state.multiplayer:
    st.write(f"Current Player: {st.session_state.player_names[st.session_state.current_player]}")
    st.info("Both players should use the same invite link to join the same game session.")

# --- Timer Display ---
if st.session_state.start_time:
    st.session_state.elapsed_time = int(time.time() - st.session_state.start_time)
    st.write(f"⏱️ Elapsed Time: {st.session_state.elapsed_time} seconds")

# --- Hint System ---
def get_hint(secret, guess):
    hints = []
    if secret % 2 == 0:
        hints.append("even")
    else:
        hints.append("odd")
    if secret % 5 == 0:
        hints.append("divisible by 5")
    if secret > guess:
        hints.append("greater than your guess")
    elif secret < guess:
        hints.append("less than your guess")
    return f"Hint: The number is {', '.join(hints)}."

# --- Main Game Logic ---
if not st.session_state.game_over:
    guess_str = st.text_input("Enter your guess:", value="", max_chars=5, help=f"Type a number between {st.session_state.range_min} and {st.session_state.range_max}")
    guess_btn = st.button("Guess", use_container_width=True)
    if guess_btn and guess_str.isdigit():
        guess = int(guess_str)
        if st.session_state.range_min <= guess <= st.session_state.range_max:
            st.session_state.attempts += 1
            st.session_state.hint = get_hint(st.session_state.secret_number, guess)
            if guess == st.session_state.secret_number:
                st.session_state.result = f"🎉 {st.session_state.player_names[st.session_state.current_player] if st.session_state.multiplayer else 'Congratulations'}! You guessed the number in {st.session_state.attempts} attempts!"
                st.session_state.game_over = True
                # Score and leaderboard
                score = max(0, st.session_state.max_attempts - st.session_state.attempts + 1)
                if st.session_state.multiplayer:
                    st.session_state.scores[st.session_state.current_player] += score
                    st.session_state.leaderboard.append({
                        'player': st.session_state.player_names[st.session_state.current_player],
                        'score': score,
                        'time': st.session_state.elapsed_time
                    })
                else:
                    st.session_state.leaderboard.append({
                        'player': 'You',
                        'score': score,
                        'time': st.session_state.elapsed_time
                    })
            elif guess < st.session_state.secret_number:
                st.session_state.result = "📈 Too low! Try a higher number."
            else:
                st.session_state.result = "📉 Too high! Try a lower number."
            if st.session_state.attempts == st.session_state.max_attempts and guess != st.session_state.secret_number:
                st.session_state.result = f"💔 Game Over! The secret number was {st.session_state.secret_number}."
                st.session_state.game_over = True
                # Score and leaderboard
                if st.session_state.multiplayer:
                    st.session_state.current_player = 1 - st.session_state.current_player
        else:
            st.session_state.result = f"⚠️ Enter a number between {st.session_state.range_min} and {st.session_state.range_max}."
    elif guess_btn:
        st.session_state.result = "❌ Please enter a valid number."
    st.write(st.session_state.result)
    if st.session_state.hint and not st.session_state.game_over:
        st.info(st.session_state.hint)
else:
    st.write(st.session_state.result)
    if st.button("Play Again", use_container_width=True):
        st.session_state.secret_number = random.randint(st.session_state.range_min, st.session_state.range_max)
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.session_state.result = ""
        st.session_state.hint = ""
        st.session_state.start_time = time.time()
        st.experimental_rerun()

# --- Leaderboard Display ---
st.subheader("🏆 Leaderboard")
if st.session_state.leaderboard:
    for entry in sorted(st.session_state.leaderboard, key=lambda x: (-x['score'], x['time'])):
        st.write(f"{entry['player']}: {entry['score']} points in {entry['time']}s")

# --- Score Display ---
if st.session_state.multiplayer:
    st.subheader("Multiplayer Scores")
    st.write(f"{st.session_state.player_names[0]}: {st.session_state.scores[0]} points")
    st.write(f"{st.session_state.player_names[1]}: {st.session_state.scores[1]} points")

# --- Emoji Chat Section ---
st.subheader("💬 Send Emojis!")
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []

emoji_list = ["😀", "😂", "😍", "😎", "👍", "🎉", "🥳", "😢", "😡", "🤔", "👏", "💯", "🎯", "🔥", "👀"]
cols = st.columns(len(emoji_list))
for i, emoji in enumerate(emoji_list):
    if cols[i].button(emoji, key=f"emoji_{i}"):
        sender = st.session_state.player_names[st.session_state.current_player] if st.session_state.multiplayer else "You"
        st.session_state.chat_messages.append(f"{sender}: {emoji}")

if st.session_state.chat_messages:
    for msg in st.session_state.chat_messages[-10:]:
        st.write(msg)

st.write("Thanks for playing! 👋")
