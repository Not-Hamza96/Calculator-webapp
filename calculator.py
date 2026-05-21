import streamlit as st


def update():
    c.write(st.session_state.text)


st.title("Calculator", text_alignment="center")
st.subheader(
    "Sorry yawr for the small text and no division button 😞", text_alignment="center"
)
c = st.container(border=True, width=650, height=70)
if "text" not in st.session_state:
    st.session_state.text = ""

button7, button8, button9, buttonx = st.columns(4, gap=None)
with button7:
    if st.button("7", width=120):
        st.session_state.text += "7"
        update()
with button8:
    if st.button("8", width=120):
        st.session_state.text += "8"
        update()
with button9:
    if st.button("9", width=120):
        st.session_state.text += "9"
        update()


with buttonx:
    if st.button("X", width=120):
        st.session_state.text += "*"
        update()
button4, button5, button6, buttonminus = st.columns(4, gap=None)
with button4:
    if st.button("4", width=120):
        st.session_state.text += "4"
        update()
with button5:
    if st.button("5", width=120):
        st.session_state.text += "5"
        update()
with button6:
    if st.button("6", width=120):
        st.session_state.text += "6"
        update()
with buttonminus:
    if st.button("-", width=120):
        st.session_state.text += "-"
        update()
button1, button2, button3, buttonplus = st.columns(4, gap=None)
with button1:
    if st.button("1", width=120):
        st.session_state.text += "1"
        update()
with button2:
    if st.button("2", width=120):
        st.session_state.text += "2"
        update()
with button3:
    if st.button("3", width=120):
        st.session_state.text += "3"
        update()
with buttonplus:
    if st.button("+", width=120):
        st.session_state.text += "+"
        update()
buttonclear, button0, buttondecimal, buttonequals = st.columns(4, gap=None)
with buttonclear:
    if st.button("C", width=120):
        st.session_state.text = ""
        update()
with button0:
    if st.button("0", width=120):
        st.session_state.text += "0"
        update()
with buttondecimal:
    if st.button(".", width=120):
        st.session_state.text += "."
        update()
with buttonequals:
    if st.button("=", width=120):
        try:
            st.session_state.text = eval(st.session_state.text)
        except:
            st.session_state.text = "Error"
        update()
        st.session_state.text = ""
with st.expander("Show Note"):
    st.write(
        "I could not find a place to fit the division button and the text is small as it is default , i need to learn html and css to customize all these, btw the logic behind this is all mine🙃"
    )
