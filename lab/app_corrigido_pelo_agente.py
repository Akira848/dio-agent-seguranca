# Exemplo seguro para estudo em laboratorio. Dados de acesso sao ficticios.
import sqlite3
from flask import Flask, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)


def iniciar_banco():
    con = sqlite3.connect("lab.db")
    con.execute("CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    con.execute("DELETE FROM usuarios")
    con.execute("INSERT INTO usuarios (nome, senha) VALUES (?, ?)",
                ("admin", generate_password_hash("senha-ficticia-123")))
    con.execute("INSERT INTO usuarios (nome, senha) VALUES (?, ?)",
                ("maria", generate_password_hash("outra-senha-ficticia")))
    con.commit()
    con.close()


@app.route("/login", methods=["POST"])
def login():
    nome = request.form.get("nome", "")
    senha = request.form.get("senha", "")
    con = sqlite3.connect("lab.db")
    resultado = con.execute(
        "SELECT senha FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    con.close()
    if resultado and check_password_hash(resultado[0], senha):
        return "Login realizado com sucesso", 200
    return "Usuario ou senha invalidos", 401


if __name__ == "__main__":
    iniciar_banco()
    app.run(host="127.0.0.1", port=5000)
