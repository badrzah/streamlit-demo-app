import streamlit as st  
st.title("Text Input Example")
name = st.text_input("What's your name?", placeholder="Type here...")
if name != "Type here...":
    st.write(f"Hello {name}!")
# Slider examples
st.title("Slider Examples")

# Numeric slider
number = st.slider("Pick a number", 0, 100, 50)
st.write(f"You picked: {number}")

# Time slider
from datetime import time
appointment = st.slider(
    "Schedule your appointment:",
    value=(time(11, 30), time(12, 45))
)
st.write("Your appointment:", appointment)