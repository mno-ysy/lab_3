import sqlite3

conexion = sqlite3.connect("usuarios.db")

cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
usuario TEXT,
password TEXT
)
""")

cursor.execute("INSERT INTO usuarios(usuario,password) VALUES('admin','1234')")
cursor.execute("INSERT INTO usuarios(usuario,password) VALUES('usuario','abcd')")

conexion.commit()
conexion.close()

print("Base de datos creada")
