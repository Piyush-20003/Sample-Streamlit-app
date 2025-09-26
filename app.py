import streamlit as st
import json
import os

# -------------------------
# Load or create users.json
# -------------------------
USERS_FILE = "users.json"

# If users.json does not exist, create one
if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, "w") as f:
        json.dump({}, f)

# Function to read users
def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

# Function to save users
def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


# -------------------------
# Streamlit App
# -------------------------
st.title("🚀 Login / Register Demo (Streamlit Only)")

menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Login":
    st.subheader("Login Section")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        users = load_users()
        if username in users and users[username] == password:
            st.success(f"Welcome {username} 🎉")
        else:
            st.error("Invalid username or password")

elif choice == "Register":
    st.subheader("Register Section")

    new_user = st.text_input("New Username")
    new_pass = st.text_input("New Password", type="password")

    if st.button("Register"):
        users = load_users()
        if new_user in users:
            st.error("User already exists 🚫")
        else:
            users[new_user] = new_pass
            save_users(users)
            st.success("User registered successfully ✅")
