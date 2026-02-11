import random
import streamlit as st

dot_positions = {
    1: [(1, 1)],
    2: [(0, 0), (2, 2)],
    3: [(0, 0), (1, 1), (2, 2)],
    4: [(0, 0), (0, 2), (2, 0), (2, 2)],
    5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)],
    6: [(0, 0), (0, 2), (1, 0), (1, 2), (2, 0), (2, 2)]
}

def draw_dice(number):
    dot = "\u25CF"
    positions = dot_positions[number]

    face = "---------\n"
    for row in range(3):
        line = "|"
        for col in range(3):
            if (row, col) in positions:
                line += f" {dot} "
            else:
                line += "   "
        line += "|"
        face += line + "\n"
    face += "---------"
    return face
    

st.title("Welcome to Virtual Dice Roller!")


st.write("Click the button to roll the dice!")

if st.button("Roll Dice"):
    number = random.randint(1, 6)
    st.subheader(f"You rolled: {number}")
    st.text(draw_dice(number))