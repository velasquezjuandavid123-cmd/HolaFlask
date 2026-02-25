## Importamos flask
from flask import Flask
from flask_cors import CORS 
app = Flask(__name__)
CORS(app) 

## Definimos la ruta principal
@app.route("/")
def HolaFlask():
    return "<h1>¡Hola Flask!</h1> <hr>"

@app.route("/notas")
@app.route("/notas/<float:nota1>/<float:nota2>/<float:nota3>")
def notas(nota1=0, nota2=0, nota3=0):
    resultado = (nota1 * 30 + nota2 * 30 + nota3 * 40) / 100
    return f"<h1>El resultado promedio es: {resultado}</h1><hr>"

## Definimos una tercera ruta
# 2.) Programa que indique si una persona es:
#     - Menor de edad (<18)
#     - Adulto (18–59)
#     - Adulto mayor (≥60)
# ---------------------------------------------------------
@app.route("/edades")
@app.route("/edades/<int:edad>")
def edades(edad=0):

    if edad < 18:
        R = "Menor de edad"
    elif edad < 60:
        R = "Adulto"
    else:
        R = "Adulto mayor"

    return f"<h1>La persona es: {R}</h1><hr>"

# ---------------------------------------------------------
# 3.) Programa que genere arreglos o matrices
#     Uso: /arreglos/valor_max/columnas  -> Vector
#          /arreglos/valor_max/columnas/filas -> Matriz
# ---------------------------------------------------------
import numpy as  np
@app.route("/arreglos")
@app.route("/arreglos/<int:valores>/<int:columnas>")
@app.route("/arreglos/<int:valores>/<int:columnas>/<int:filas>")
def arreglos(valores=0, columnas=0, filas=0):

    if filas == 0:
        arreglo = np.random.randint(valores, size=columnas)
    else:
        arreglo = np.random.randint(valores, size=(filas, columnas))

    return f"<h1>Arreglo aleatorio:</h1><pre>{arreglo}</pre><hr>"

if __name__ == "__main__":
    ## El valor True indica que la app se deja en modo debug
    app.run(debug=True)