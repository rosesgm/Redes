from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Lista en memoria para guardar mensajes
mensajes = []


@app.route("/", methods=["GET"])
def inicio():
    # Página principal: muestra formulario + mensajes
    return render_template("index.html", mensajes=mensajes)


@app.route("/enviar", methods=["POST"])
def enviar_desde_navegador():
    nombre = request.form.get("nombre", "Anónimo").strip() or "Anónimo"
    texto = request.form.get("texto", "").strip()

    if texto:
        mensajes.append({
            "autor": f"Navegador - {nombre}",
            "texto": texto,
            "hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    # Volver a la página principal con el mensaje agregado
    return render_template("index.html", mensajes=mensajes)


@app.route("/api/mensaje", methods=["POST"])
def api_mensaje():
    """
    Endpoint para el cliente Python.
    Espera JSON:
    {
        "cliente": "nombre",
        "texto": "mensaje"
    }
    """
    datos = request.get_json(silent=True) or {}

    cliente = datos.get("cliente", "Cliente sin nombre")
    texto = datos.get("texto", "").strip()

    if not texto:
        return jsonify({"ok": False, "error": "Texto vacío"}), 400

    registro = {
        "autor": f"Cliente Python - {cliente}",
        "texto": texto,
        "hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    mensajes.append(registro)

    print(f"[API] Mensaje de {cliente}: {texto}")

    return jsonify({"ok": True, "mensaje": "Mensaje recibido", "registro": registro})


if __name__ == "__main__":
    # Escucha en todas las IP para usarlo también en LAN
    app.run(host="0.0.0.0", port=8080, debug=False)
