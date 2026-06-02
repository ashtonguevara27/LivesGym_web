# Importamos Flask y la función para renderizar HTML
from flask import Flask, render_template

# Creamos la aplicación Flask
app = Flask(__name__)

# Ruta principal del sitio
@app.route("/")
def home():

    # Renderiza templates/index.html
    return render_template("index.html")


# Página de planes del gimnasio
@app.route("/planes")
def planes():

    return render_template("planes.html")


# Página de contacto
@app.route("/contacto")
def contacto():

    return render_template("contacto.html")


# Ejecuta el servidor local
if __name__ == "__main__":

    # debug=True reinicia automáticamente al guardar cambios
    app.run(debug=True)