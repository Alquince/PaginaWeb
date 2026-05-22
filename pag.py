from flask import Flask, render_template, redirect, url_for, request, session

app = Flask(__name__)

# Clave secreta necesaria para usar sesiones
app.secret_key = "clave_secreta_tienda_katanas"


# Lista de productos de la tienda ficticia
productos = [
    {
        "id": 1,
        "nombre": "KATANA ENMA",
        "categoria": "Anime",
        "precio": 180000,
        "imagen": "enma.jpg",
        "descripcion": "Katana decorativa inspirada en el personaje Roronoa Zoro de One Piece.",
        "material": "Hoja: Acero al carbono 1060, Guardia: Hierro tallado, Vaina de Katana: Madera lacada.",
        "dimensiones": "Longitud con manga: 103 cm, Longitud de la hoja: 71 cm, Grosor de la hoja: 4 mm."
    },
    {
        "id": 2,
        "nombre": "HACHA LEVIATHAN",
        "categoria": "Videojuegos",
        "precio": 220000,
        "imagen": "hachalev.jpg",
        "descripcion": "Hacha decorativa inspirada en el personaje Kratos del juego God of War.",
        "material": "Hoja: acero decorado, Mango: metálico con acabado en bronce antiguo",
        "dimensiones": "Longitud total: 136 cm, Longitud de la hoja: 42 cm, Grosor de la hoja: 5 mm."
    },
    {
        "id": 3,
        "nombre": "KATANA SANDAI KITETSU.",
        "categoria": "Anime",
        "precio": 195000,
        "imagen": "sandaikitetsu.jpg",
        "descripcion": "Katana decorativa inspirada en el personaje Roronoa Zoro de One Piece.",
        "material": "Hoja: Acero al carbono 1060, Guardia: Hierro tallado, Vaina de Katana: Madera lacada.",
        "dimensiones": "Longitud con manga: 103 cm, Longitud de la hoja: 71 cm, Grosor de la hoja: 5 mm."
    },
    {
        "id": 4,
        "nombre": "ESPADAS DEL CAOS",
        "categoria": "Videojuegos",
        "precio": 250000,
        "imagen": "espadascaos.jpg",
        "descripcion": "Espadas decorativas inspiradas en el personaje Kratos del juego God of War.",
        "material": "Hoja: acero decorado, Mango: metálico con acabado en bronce antiguo",
        "dimensiones": "Longitud total: 54 cm, Longitud de la hoja: 32 cm, Grosor de la hoja: 4 mm."
    }
]


# Página de inicio
@app.route("/")
def inicio():
    return render_template("index.html")


# Página del catálogo
@app.route("/productos")
def mostrar_productos():
    return render_template("productos.html", productos=productos)


# Página de detalle de cada producto
@app.route("/producto/<int:id_producto>")
def detalle_producto(id_producto):
    producto_encontrado = None

    for producto in productos:
        if producto["id"] == id_producto:
            producto_encontrado = producto
            break

    return render_template("detalle.html", producto=producto_encontrado)


# Agregar producto al carrito
@app.route("/agregar_carrito/<int:id_producto>")
def agregar_carrito(id_producto):
    if "carrito" not in session:
        session["carrito"] = []

    carrito = session["carrito"]
    carrito.append(id_producto)
    session["carrito"] = carrito

    return redirect(url_for("ver_carrito"))


# Ver carrito
@app.route("/carrito")
def ver_carrito():
    carrito_ids = session.get("carrito", [])

    productos_carrito = []
    total = 0

    for id_producto in carrito_ids:
        for producto in productos:
            if producto["id"] == id_producto:
                productos_carrito.append(producto)
                total += producto["precio"]

    return render_template("carrito.html", productos_carrito=productos_carrito, total=total)


# Eliminar un producto del carrito
@app.route("/eliminar_carrito/<int:id_producto>")
def eliminar_carrito(id_producto):
    carrito = session.get("carrito", [])

    if id_producto in carrito:
        carrito.remove(id_producto)

    session["carrito"] = carrito

    return redirect(url_for("ver_carrito"))


# Vaciar carrito
@app.route("/vaciar_carrito")
def vaciar_carrito():
    session["carrito"] = []
    return redirect(url_for("ver_carrito"))


# Formulario de pedido ficticio
@app.route("/pedido", methods=["GET", "POST"])
def pedido():
    carrito = session.get("carrito", [])

    if len(carrito) == 0:
        return redirect(url_for("ver_carrito"))

    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        direccion = request.form["direccion"]

        session["carrito"] = []

        return render_template(
            "confirmacion.html",
            nombre=nombre,
            correo=correo,
            direccion=direccion
        )

    return render_template("pedido.html")


# Ejecutar aplicación
if __name__ == "__main__":
    app.run(debug=True)