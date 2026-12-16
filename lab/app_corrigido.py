# Versao com consulta parametrizada, para o teste de validacao.
# Dados e senhas sao ficticios. Rode apenas em 127.0.0.1, em laboratorio.
import sqlite3
from flask import Flask, request

app = Flask(__name__)


def iniciar_banco():
    con = sqlite3.connect("lab.db")
    con.execute("CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    con.execute("DELETE FROM usuarios")
    con.execute("INSERT INTO usuarios (nome, senha) VALUES ('admin', 'senha-ficticia-123')")
    con.execute("INSERT INTO usuarios (nome, senha) VALUES ('maria', 'outra-senha-ficticia')")
    con.commit()
    con.close()


@app.route("/login", methods=["POST"])
def login():
    nome = request.form.get("nome", "")
    senha = request.form.get("senha", "")
    con = sqlite3.connect("lab.db")
    # Os valores sao passados separados do comando SQL
    resultado = con.execute(
        "SELECT id FROM usuarios WHERE nome = ? AND senha = ?", (nome, senha)
    ).fetchone()
    con.close()
    if resultado:
        return "Login realizado com sucesso", 200
    return "Usuario ou senha invalidos", 401


if __name__ == "__main__":
    iniciar_banco()
    app.run(host="127.0.0.1", port=5000)
