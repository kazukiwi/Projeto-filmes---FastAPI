from fastapi import FastAPI
from funcoes import criar_filme, atualizar_filmes, listar_filmes, deletar_filme

#Rodar fastapi = python -m uvicorn api:app --reload

#Para testar as rotas no fastapi
# /docs > documentação Swagger
# /redoc > documentação Redoc

app = FastAPI(title="Gerenciador de Filmes")

#GET - Pegar/Listar
#POST - Enviar/Cadastrar
#PUT - Atualizar
#DELETE - Deletar

#API sempre retorna dados en JSON (Chave: Valor)
@app.get("/")
def home():
    return {
        "Mensagem": "Bem vindo ao Gerenciador de Filme! 🎬"
    }
