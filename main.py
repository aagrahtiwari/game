import streamlit as st
from styles import apply_custom_styles
from tic_tac_toe import render_tic_tac_toe, reset_game
from connect_four import render_connect_four, reset_game_c4

st.set_page_config(page_title="Multi-Game Dashboard", page_icon="🎮", layout="centered")

# Apply custom styles globally
apply_custom_styles()

def main():
    st.sidebar.title("🎮 Game Dashboard")
    st.sidebar.markdown("Welcome to the Ultimate Board Game Collection!")

    # Select Game
    game_choice = st.sidebar.radio(
        "Choose a Game:",
        ("Tic Tac Toe (3x3)", "Connect Four"),
        index=0
    )

    # Select Opponent
    opponent_choice = st.sidebar.radio(
        "Choose Opponent:",
        ("Play with Friend", "Play with AI"),
        index=1
    )

    # Reset specific game state if requested
    if st.sidebar.button("Restart Current Game"):
        if game_choice == "Tic Tac Toe (3x3)":
            reset_game()
        elif game_choice == "Connect Four":
            reset_game_c4()
        st.rerun()
        
    st.sidebar.markdown("---")
    st.sidebar.markdown("Made with ❤️ using Streamlit")

    # Render selected game
    opponent_type = 'AI' if opponent_choice == "Play with AI" else 'Friend'
    
    if game_choice == "Tic Tac Toe (3x3)":
        render_tic_tac_toe(opponent_type)
    elif game_choice == "Connect Four":
        render_connect_four(opponent_type)

if __name__ == "__main__":
    main()
