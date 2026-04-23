import streamlit as st
import os
#TEXT ELEMENTS
st.title("This is title")
st.header("This is header")
st.subheader("this is subheader")
st.markdown("This is _markdown_")
st.caption("This is caption")
st.divider()
st.code("Copy this link")
st.image(os.path.join("static", "test.jpeg"), caption="This is image")



st.divider()
st.title("Advanced forms")

with st.form(key="user_info", clear_on_submit=True):
    namef = st.text_input("Enter your first name")
    namel = st.text_input("Enter your last name")
    age = st.number_input("Enter your age", min_value=0, max_value=120, step=1)
    email = st.text_input("Enter your email")
    submit_button = st.form_submit_button(label="Submit")

if submit_button:
    st.write(namef)
    st.write(namel)
    st.write(age)
    st.write(email)
    st.success("Form submitted successfully!")
else:
    st.warning("Please fill out the form and submit it.")



#session state
if"count" not in st.session_state:
    st.session_state.count= 0


st.write(f"Count: {st.session_state.count}")

if st.button("Increment"):
    st.session_state.count +=1
    st.write(f"Count: {st.session_state.count}")


    

    

import streamlit as st

if "step" not in st.session_state:
    st.session_state.step = 1

if "info" not in st.session_state:
    st.session_state.info = {}

def go_topage2():
    st.session_state.step = 2


def go_topage1():
    st.session_state.step=1


if st.session_state.step == 1:
    st.title("Welcome to page 1")
    st.header("This is the first page of the app")
    st.subheader("Click the button to go to page 2")
    st.balloons()

    st.button("Go to page 2",on_click=go_topage2)

elif st.session_state.step == 2:
    st.title("Welcome to page 2")
    st.header("This is the second page of the app")
    st.subheader("Click the button to go to back to page 1")
    st.balloons()

    st.button("Back",on_click=go_topage1)