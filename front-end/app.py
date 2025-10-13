import streamlit as st
st.set_page_config(page_title="Harimovies", page_icon="🎬")

st.title("Harimovie 🎥")

menu = st.sidebar.radio("Menu", ["Adicionar", "Listar", "Atualizar", "Deletar"])