import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from geopy.distance import geodesic
import os

def main():
    st.title("📍 Área do Usuário Leste")

    if not os.path.exists("data/defeitos_leste.csv"):
        st.warning("Nenhum arquivo de defeitos foi importado ainda.")
        return

    df = pd.read_csv("data/defeitos_leste.csv")

    estrutura = st.text_input("Buscar estrutura")
    if estrutura:
        resultados = df[df["ESTRUTURA"].astype(str).str.contains(estrutura, case=False, na=False)]
        st.write(f"{len(resultados)} resultado(s) encontrado(s).")
        st.dataframe(resultados[["ESTRUTURA", "DEFEITO", "LATITUDE", "LONGITUDE"]])

        for _, row in resultados.iterrows():
            lat, lon = row["LATITUDE"], row["LONGITUDE"]
            if pd.notna(lat) and pd.notna(lon):
                url = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
                st.markdown(f"[Abrir no Google Maps]({url})")

    st.subheader("📡 Mostrar estruturas próximas")
    local = st.text_input("Digite sua localização atual (latitude,longitude)")
    if local:
        try:
            lat_user, lon_user = map(float, local.split(","))
            mapa = folium.Map(location=[lat_user, lon_user], zoom_start=14)
            folium.Marker([lat_user, lon_user], tooltip="Você está aqui", icon=folium.Icon(color="blue")).add_to(mapa)

            for _, row in df.iterrows():
                lat, lon = row["LATITUDE"], row["LONGITUDE"]
                if pd.notna(lat) and pd.notna(lon):
                    dist = geodesic((lat_user, lon_user), (lat, lon)).meters
                    if dist <= 300:
                        html_popup = f'''
                        <div style="width: 250px;">
                            <b>ESTRUTURA:</b> {row['ESTRUTURA']}<br>
                            <b>DEFEITO:</b> {row['DEFEITO']}<br>
                            <b>QUANTIDADE:</b> {row['QUANTIDADE']}<br>
                            <b>INSTALACAO:</b> {row['INSTALACAO']}<br>
                            <b>DATA_DETECCAO:</b> {row['DATA_DETECCAO']}<br><br>
                            <form action="#" method="post">
                                <input type="hidden" name="estrutura" value="{row['ESTRUTURA']}">
                                <input type="submit" value="Fechar">
                            </form>
                        </div>
                        '''
                        popup = folium.Popup(html_popup, max_width=300)
                        folium.Marker([lat, lon], tooltip=row["ESTRUTURA"], popup=popup).add_to(mapa)

            st_data = st_folium(mapa, width=700, height=500)

            st.subheader("📌 Fechar estrutura")
            estrutura_fechada = st.text_input("Nome da estrutura que deseja fechar")
            foto = st.file_uploader("Enviar foto da estrutura", type=["jpg", "png", "jpeg"])
            if st.button("Fechar estrutura"):
                if estrutura_fechada and foto:
                    os.makedirs("photos", exist_ok=True)
                    with open(f"photos/{estrutura_fechada}.jpg", "wb") as f:
                        f.write(foto.read())

                    row = df[df["ESTRUTURA"] == estrutura_fechada].iloc[0]
                    fechamento = {
                        "ESTRUTURA": row["ESTRUTURA"],
                        "DEFEITO": row["DEFEITO"],
                        "QUANTIDADE": row["QUANTIDADE"],
                        "INSTALACAO": row["INSTALACAO"],
                        "DATA_DETECCAO": row["DATA_DETECCAO"]
                    }
                    os.makedirs("data", exist_ok=True)
                    if os.path.exists("data/fechamentos.csv"):
                        df_fechados = pd.read_csv("data/fechamentos.csv")
                        df_fechados = pd.concat([df_fechados, pd.DataFrame([fechamento])], ignore_index=True)
                    else:
                        df_fechados = pd.DataFrame([fechamento])
                    df_fechados.to_csv("data/fechamentos.csv", index=False)
                    st.success("Estrutura fechada com sucesso!")
                else:
                    st.warning("Preencha todos os campos.")
        except:
            st.error("Formato inválido. Use: -5.12345,-38.12345")