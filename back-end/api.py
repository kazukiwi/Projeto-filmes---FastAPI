from fastapi import FastAPI
from funcoes import criar_filme, atualizar_filmes, listar_filmes, deletar_filme, buscar_filme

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

@app.put("/filmes/atualizar/{id_filme}")
def atualizar_filme(id_filme:int, novo_titulo:str, novo_genero: str, novo_ano: int, nova_avaliacao: float):
    filme = buscar_filme(id_filme)
    if filme:
        atualizar_filmes(id_filme, novo_titulo, novo_genero, novo_ano, nova_avaliacao)
        return {"mensagem": "Filme atualizado com sucesso! ✅"}
    else:
        return {"mensagem": "Filme não encontrado! ❌"}
    
@app.delete("/filme/deletar/{id_filme}")
def deletar_filmes(id_filme:int):
    filme = deletar_filme(id_filme)
    if not filme:
        return {"mensagem": "Filme deletado com sucesso! ✅"}
    else:
        return {"mensagem": "Erro ao deletar o filme! ❌"}
