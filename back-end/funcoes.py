from conexao import conectar

def criar_tabela():
    conexao, cursor = conectar()
    if conexao:  
        try:
            cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id SERIAL PRIMARY KEY,
            titulo TEXT NOT NULL,
            genero TEXT NOT NULL,
            ano INTEGER NOT NULL,
            avaliacao REAL
        )
        """)
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao criar a tabela: {erro}")
        finally:
            cursor.close()
            conexao.close()

def criar_filme(titulo, genero, ano, avaliacao):
    conexao, cursor = conectar()
    if conexao:  
        try:
            cursor.execute("""
        INSERT INTO movies (titulo, genero, ano, avaliacao)
        VALUES (%s, %s, %s, %s)
        """, (titulo, genero, ano, avaliacao))
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao inserir o filme: {erro}")
        finally:
            cursor.close()
            conexao.close()

def listar_filmes():
    conexao, cursor = conectar()
    if conexao:  
        try:
            cursor.execute("""
        SELECT * FROM movies ORDER BY id
        """)
            return cursor.fetchall()
        except Exception as erro:
            print(f"Erro ao listar os filmes: {erro}")
            return []
        finally:
            cursor.close()
            conexao.close()

def atualizar_filmes(id_filme, novo_titulo, novo_genero, novo_ano, nova_avaliacao):
    conexao, cursor = conectar()
    if conexao:
        try:
            cursor.execute(
                "UPDATE movies SET titulo = %s, genero = %s, ano = %s, avaliacao = %s WHERE id = %s", 
            (novo_titulo, novo_genero, novo_ano, nova_avaliacao, id_filme)
            )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao atualizar um filme: {erro}")
        finally:
            cursor.close()
            conexao.close()

def buscar_filme(titulo):
    conexao, cursor = conectar()
    if conexao:
        try:
            cursor.execute("""
            SELECT * FROM movies WHERE titulo ILIKE %s
            """, (f"%{titulo}%",))
            return cursor.fetchall()
        except Exception as erro:
            print(f"Erro ao buscar um filme: {erro}")
            return []
        finally:
            cursor.close()
            conexao.close()

def deletar_filme(id_filme):
    conexao, cursor = conectar()
    if conexao:
        try:
            cursor.execute("""
            DELETE FROM movies WHERE id = %s
            """, (id_filme,))
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao deletar um filme: {erro}")
        finally:
            cursor.close()
            conexao.close()

def buscar_filme(id_filme):
    conexao, cursor = conectar()
    if conexao:  
        try:
            cursor.execute("""
        SELECT * FROM movies WHERE id = %s
        """, (id_filme,))
            return cursor.fetchone()
        except Exception as erro:
            print(f"Erro ao buscar o filme: {erro}")
            return {}
        finally:
            cursor.close()
            conexao.close()