import streamlit as st
from pages import admin, leste

def main():
    st.title("🔐 Acesso ao Sistema Defeitos Leste")
    user = st.text_input("Usuário")
    password = st.text_input("Senha", type="password")
    if st.button("Entrar"):
        if user == "admin" and password == "admin":
            st.session_state["user"] = "admin"
        elif user == "leste" and password == "leste123":
            st.session_state["user"] = "leste"
        else:
            st.error("Usuário ou senha inválidos.")

    if "user" in st.session_state:
        if st.session_state["user"] == "admin":
            admin.main()
        elif st.session_state["user"] == "leste":
            leste.main()