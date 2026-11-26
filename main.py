# Taller Flask - Ejercicios 1 y 2
# Aplicacion con un menu principal y dos formularios

from flask import Flask, render_template, request

app = Flask(__name__)

# Valor de cada tarro de pintura
PRECIO_TARRO = 9000

# Usuarios registrados (usuario: contraseña)
usuarios = {
    "juan": "admin",
    "pepe": "user"
}


def calcular_descuento(edad):
    """Devuelve el porcentaje de descuento segun la edad"""
    if edad >= 18 and edad <= 30:
        return 0.15
    elif edad > 30:
        return 0.25
    else:
        return 0


def calcular_compra(edad, cantidad):
    """Calcula el total sin descuento, el descuento y el total a pagar"""
    total_sin_descuento = cantidad * PRECIO_TARRO
    porcentaje = calcular_descuento(edad)
    descuento = total_sin_descuento * porcentaje
    total_pagar = total_sin_descuento - descuento
    # se dejan como enteros porque son pesos chilenos
    return total_sin_descuento, int(descuento), int(total_pagar), porcentaje


def validar_usuario(nombre, clave):
    """Revisa si el usuario y la contraseña son correctos y devuelve el mensaje"""
    if nombre == "juan" and usuarios["juan"] == clave:
        return "Bienvenido administrador juan"
    elif nombre == "pepe" and usuarios["pepe"] == clave:
        return "Bienvenido usuario pepe"
    else:
        return "Usuario o contraseña incorrectos"


# Pagina principal con el menu
@app.route("/")
def index():
    return render_template("index.html")


# Ejercicio 1: calculo de compras de pintura
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = request.form["edad"]
        cantidad = request.form["cantidad"]

        # se valida que los datos esten bien ingresados
        if nombre.strip() == "" or edad == "" or cantidad == "":
            error = "Debes completar todos los campos"
        elif not edad.isdigit() or not cantidad.isdigit():
            error = "La edad y la cantidad deben ser numeros enteros positivos"
        else:
            edad = int(edad)
            cantidad = int(cantidad)
            total_sin_descuento, descuento, total_pagar, porcentaje = calcular_compra(edad, cantidad)

            resultado = {
                "nombre": nombre,
                "total_sin_descuento": total_sin_descuento,
                "porcentaje": int(porcentaje * 100),
                "descuento": descuento,
                "total_pagar": total_pagar
            }

    return render_template("ejercicio1.html", resultado=resultado, error=error)


# Ejercicio 2: inicio de sesion
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        nombre = request.form["nombre"]
        clave = request.form["clave"]
        mensaje = validar_usuario(nombre, clave)

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
