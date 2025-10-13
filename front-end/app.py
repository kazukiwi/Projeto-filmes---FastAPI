import streamlit as st
import requests
st.set_page_config(page_title="Harimovies", page_icon="🎬")

st.title("Harimovie 🎥")

API_URL = "http://127.0.0.1:8000"

#Menu lateral sidebar
menu = st.sidebar.radio("Navegação", ["Catalogo", "Criar"])

if menu == "Catalogo":
    st.subheader("Todos os filmes disponíveis 🎞")
    response = requests.get(f"{API_URL}/filmes/catalogo")
    if response.status_code == 200:
        filmes = response.json().get("filmes", [])
        if filmes:
            for filme in filmes:
                st.write(f"**🎬{filme['titulo']}** ({filme['ano']})  \n 📌{filme['genero']}  \n ⭐{filme['avaliacao']}")
                st.write("---")
        else:
            st.info("Nenhum filme cadastrado")
    else:
        st.error("Erro ao conectar na API")

if menu == "Criar":
    st.subheader("Adicionar filme a lista de filmes disponíveis")