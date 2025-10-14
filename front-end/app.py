import streamlit as st
import requests
st.set_page_config(page_title="Harimovies", page_icon="🎬")

st.title("Harimovie 🎥")

API_URL = "http://127.0.0.1:8000"

#Menu lateral sidebar
menu = st.sidebar.radio("Navegação", ["Catalogo", "Adicionar filme"])

if menu == "Catalogo":
    st.subheader("Todos os filmes disponíveis 🎞")
    response = requests.get(f"{API_URL}/filmes/catalogo")
    if response.status_code == 200:
        filmes = response.json().get("filmes", [])
        if filmes:
            for filme in filmes:
                st.write("---")
                st.write(f"**🎬{filme['titulo']}** ({filme['ano']})  \n 📌{filme['genero']}  \n ⭐{filme['avaliacao']}")
        else:
            st.info("Nenhum filme cadastrado")
    else:
        st.error("Erro ao conectar na API")

elif menu == "Adicionar filme":
    st.subheader("Adicionar filme a lista de filmes disponíveis \(￣︶￣*\))")
    titulo = st.text_input("Titulo do filme", placeholder="Titulo")
    genero = st.text_input("Genero", placeholder="Genero do fillme") 
    ano = st.number_input("Ano de lançamento", min_value=1900, max_value=2100)
    avaliacao = st.number_input("Avaliação", min_value=0, max_value=10)

    if st.button("Salvar filme 🍿"):
        params = {
            "titulo": titulo,
            "genero": genero,
            "ano": ano,
            "avaliacao": avaliacao
            }
        response = requests.post(f"{API_URL}/filmes/criar", params= params)
        if response.status_code == 200:
            st.success("Filme cadastrado com sucesso! ✅")
        else:
            st.error(f"Erro ao adicionar o filme {titulo}! ❌")