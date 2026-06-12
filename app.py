from flask import Flask, render_template
import os
import psycopg2

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "Inventario DevOps")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT", "5432")
    )

@app.route("/")
def home():
    try:
        conn = get_connection()
        conn.close()
        estado = "🟢 Conectado"
    except:
        estado = "🔴 Desconectado"

    return render_template(
        "index.html",
        app_name=APP_NAME,
        version=APP_VERSION,
        estado=estado
    )

@app.route("/productos")
def productos():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id,nombre,precio,stock
        FROM productos
        ORDER BY id
    """)

    productos = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "productos.html",
        productos=productos
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)