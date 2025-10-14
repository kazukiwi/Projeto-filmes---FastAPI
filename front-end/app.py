import streamlit as st
import requests
st.set_page_config(page_title="Harimovies", page_icon="🎬")

st.title("Harimovie 🎥")

API_URL = "http://127.0.0.1:8000"

#Menu lateral sidebar
menu = st.sidebar.radio("Navegação", ["Catalogo", "Adicionar filme", "Atualizar filme", "Deletar filme"])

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

elif menu == "Atualizar filme":
    st.subheader("Atualizar filme na lista de filmes disponíveis")
    id_filme = st.number_input("ID do filme", min_value=1, max_value=1000, step=1)
    titulo_novo = st.text_input("Novo Titulo do filme", placeholder="Novo titulo")
    genero_novo = st.text_input("Novo Genero do filme", placeholder="Novo genero")
    ano_novo = st.number_input("Novo ano de lançamento", min_value=1900, max_value=2100)
    nova_avaliacao = st.number_input("Nova avaliação", min_value=0.0, max_value=10.0, step=0.1)

    if st.button("Atualizar filme"):
        params = {
            "id_filme": id_filme,
            "novo_titulo": titulo_novo,
            "novo_genero": genero_novo,
            "novo_ano": ano_novo,
            "nova_avaliacao": nova_avaliacao
        }
        response = requests.put(f"{API_URL}/filmes/atualizar/{id_filme}", params= params)
        if response.status_code == 200:
            params = response.json()
            if "erro" in params:
                st.warning(params["erro"])
            else:
                st.success("Filme cadastrado com sucesso! ✅")
        else:
            st.error(f"Erro ao atualizar o filme {titulo_novo}! ❌")

elif menu == "Deletar filme":
    st.subheader("Deletar filme na lista de filmes disponíveis")
    id_filme = st.number_input("ID do filme", min_value=1, max_value=1000, step=1)

    if st.button("Deletar filme"):
        response = requests.delete(f"{API_URL}/filmes/deletar/{id_filme}")
        if response.status_code == 200:
            params = response.json()
            if "erro" in params:
                st.warning(params["erro"])
            else:
                st.success("Filme deletado com sucesso! ✅")
        else:
            st.error("Erro ao deletar o filme")