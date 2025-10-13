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

@app.get("/filmes/catalogo")
def catalogo():
    filmes = listar_filmes()
    lista = []
    for filme in filmes:
        lista.append({
            "id": filme[0], 
            "titulo": filme[1], 
            "genero": filme[2], 
            "ano": filme[3], 
            "avaliacao": filme[4]
        })
    return {"filmes": lista}

@app.post("/filmes/criar")
def adicionar_filme(titulo: str, genero: str, ano: int, avaliacao: float):
    criar_filme(titulo, genero, ano, avaliacao)
    return {"mensagem": "Filme adicionado com sucesso!"}