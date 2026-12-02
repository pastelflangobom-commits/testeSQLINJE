
import sqlite3

def buscar_usuario(nome):
    conexao = sqlite3.connect("teste.db")

    consulta = (
        "SELECT * FROM usuarios WHERE nome = '" + nome + "'"
    )

    resultado = conexao.execute(consulta).fetchall()
    conexao.close()

    return resultado
