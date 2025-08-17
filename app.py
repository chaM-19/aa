import streamlit as st
import time
# --- Config ---
st.set_page_config(page_title="Gift for Dabba 🎁", page_icon="🎁", layout="centered")

# --- Title & Header ---
st.markdown("<h1 style='text-align: center;'>🎁 A Special and Unique Surprise Just for You Manu</h1>", unsafe_allow_html=True)
st.markdown("### Hey Manu beta! 🐒😎")
st.write("Chalu made this little unique gift for you 😂. Wait before opening, read the message calmly beta. Otherwise i will beat you 🤨. Take a deep breath... and tap the button below to unwrap it 🎁")

# --- Gift Button ---
if st.button("🎀 Unwrap Gift"):
    with st.spinner("Opening your gift..."):
        time.sleep(2)

    st.balloons()
    st.success("Tada! Here’s your surprise 🌈")

    # --- Message Section ---
    st.markdown("### 💌 A Little message for you")
    st.markdown("""
                > "Manu ji, read with full concentration 😄,
    > Hy manu you are a wonderful person, and I just wanted to take a moment to remind you of that.
    > You make people feel special and happy, when they are around you.
    > As i told you're unique fellow😂. 
    > Be as you are, and never change for anyone.
    > I met a person like you for the first time in my life, and I am so grateful for that😊.
    > I know sometimes i hurt you, but please know that it was never my intention.
    > But manu don't get that much angry yaar😂. It's not good beta.
    > But whatever the situation at last, you will end up smiling.
    > I just wanted to make you smile, and i hope i did.
    > You matter more than you know and I’m lucky to know you. 💙"
    > Stay happy beta🤩.
    """)



    # --- Secret Message ---
    st.markdown("### 🗝️ Secret Message")
    with st.expander("Beta open karo is message ko"):
        st.markdown("I like you manu ji 😊")
        st.markdown("You're irreplaceable. Keep shining! 🌟")
        st.markdown("Hope you loved this little gift. 😍")
        st.markdown("And yaar don't think i copied from chatgpt 😂, i have written all the message by my own 😄, Hopefully you like it")
        st.markdown("Did i make you feel special?🤣😂")

# --- Footer ---
st.markdown("---")
st.caption("Specially made for you dabba 💝")

