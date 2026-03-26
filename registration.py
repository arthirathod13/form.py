import streamlit as st

st.title("User Registration Form")

# Create form
with st.form("registration_form"):
    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    submit = st.form_submit_button("Submit")

# Validation after submit
if submit:
    if not first_name or not last_name or not email or not password or not confirm_password:
        st.error("All fields are required!")
    elif password != confirm_password:
        st.error("Passwords do not match!")
    else:
        st.success("Registration successful!")
        st.write("Welcome,", first_name, last_name)