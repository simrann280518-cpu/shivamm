import streamlit as st

st.set_page_config(page_title="Propose Day 💖")

st.title("💖 Happy Propose Day 💖")
st.image("photo.jpg")

st.write("My Dopamine ❤️")

# Fixed Name
name = "My Dopamine"

message = st.selectbox(
    "Choose Message",
    [
       
        "I love you🌸Will you be mine forever...??"
    ]
)

if st.button("Send Wish"):
    st.success(f"{name}, {message}")