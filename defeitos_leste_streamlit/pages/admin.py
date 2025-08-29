import streamlit as st
import pandas as pd
import os

def main():
    st.title("👨‍💼 Área do Administrador")

    uploaded_file = st.file_uploader("Importar arquivo Excel com defeitos", type=["xlsx"])
    if uploaded_file:
        df = pd.read_excel(uploaded_file, engine="openpyxl")
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/defeitos_leste.csv", index=False)
        st.success("Arquivo importado com sucesso!")

    if os.path.exists("data/fechamentos.csv"):
        st.subheader("📋 Registros de Fechamento")
        df_fechados = pd.read_csv("data/fechamentos.csv")
        st.dataframe(df_fechados)

    st.subheader("📸 Fotos Enviadas")
    if os.path.exists("photos"):
        fotos = os.listdir("photos")
        for foto in fotos:
            st.image(f"photos/{foto}", caption=foto, width=300)