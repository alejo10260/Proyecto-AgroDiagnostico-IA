from flask import Flask, render_template, request, jsonify
from creador_arbol import creador_arbol
from ArbolDecision import ArbolDecision
from OllamaService import OllamaService

app = Flask(__name__)

# Crear sistema
creador = creador_arbol()
raiz = creador.crear_arbol()
arbol = ArbolDecision(raiz)
ia = OllamaService()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/start")
def start():
    nodo = arbol.raiz
    return jsonify(obtener_nodo(nodo))


@app.route("/responder", methods=["POST"])
def responder():
    data = request.json
    nodo = reconstruir_nodo(data["nodo"])

    if data["respuesta"] == "si":
        nodo = nodo.si
    elif data["respuesta"] == "no":
        nodo = nodo.no
    else:
        nodo = nodo.opciones[data["respuesta"]][1]

    return jsonify(obtener_nodo(nodo))


# ===== FUNCIONES =====

def obtener_nodo(nodo):
    if nodo.es_hoja():
        respuesta = ia.explicar(nodo.causa, nodo.solucion)
        return {"tipo": "resultado", "texto": respuesta}

    if nodo.opciones:
        return {
            "tipo": "opciones",
            "pregunta": nodo.pregunta,
            "opciones": {k: v[0] for k, v in nodo.opciones.items()},
            "nodo": serializar(nodo)
        }

    return {
        "tipo": "pregunta",
        "pregunta": nodo.pregunta,
        "nodo": serializar(nodo)
    }


def serializar(nodo):
    return id(nodo)


def reconstruir_nodo(nodo_id):
    # simplificado (mantenemos en memoria)
    return buscar_nodo(arbol.raiz, nodo_id)


def buscar_nodo(nodo, nodo_id):
    if id(nodo) == nodo_id:
        return nodo

    if nodo.si:
        res = buscar_nodo(nodo.si, nodo_id)
        if res: return res

    if nodo.no:
        res = buscar_nodo(nodo.no, nodo_id)
        if res: return res

    if nodo.opciones:
        for _, (_, n) in nodo.opciones.items():
            res = buscar_nodo(n, nodo_id)
            if res: return res

    return None


if __name__ == "__main__":
    app.run(debug=True)