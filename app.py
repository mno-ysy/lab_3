from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def login():
    return '''
        <form method="POST" action="/auth">
            Usuario: <input name="usuario"><br>
            Password: <input name="password"><br>
            <button type="submit">Login</button>
        </form>
    '''

@app.route("/auth", methods=["POST"])
def auth():

    usuario = request.form["usuario"]
    password = request.form["password"]
    
    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()

    query = "SELECT * FROM usuarios WHERE usuario=? AND password=?"
    
    resultado = cursor.execute(query, (usuario, password)).fetchone()
    
    if resultado:
        return "Acceso concedido"
    else:
        return "Acceso denegado"

if __name__ == "__main__":
    app.run(debug=True)
