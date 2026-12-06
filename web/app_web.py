from flask import Flask, render_template, request, jsonify
from rag.ragcompleto import ModeloRAG

app = Flask(__name__)

print("Inicializando ModeloRAG...")
asistente_rag = ModeloRAG()
print("ModeloRAG listo.")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/preguntar", methods=["POST"])
def preguntar():
    datos = request.get_json()
    pregunta = datos.get("pregunta", "").strip()

    if not pregunta:
        return jsonify({"error": "La pregunta no puede estar vacía."}), 400

    mostrar_contexto = pregunta.lower().startswith("contexto ")
    pregunta_limpia = pregunta[len("contexto "):] if mostrar_contexto else pregunta

    fragmentos = asistente_rag.recuperar(pregunta_limpia)
    contexto = "\n\n".join(f.page_content for f in fragmentos)

    try:
        respuesta = asistente_rag.cadena.invoke({
            "contexto": contexto,
            "pregunta": pregunta_limpia
        })
        texto_respuesta = respuesta.content
    except Exception as error:
        return jsonify({"error": f"Error al consultar el modelo: {error}"}), 500

    paginas = sorted({f.metadata.get("page", 0) + 1 for f in fragmentos})

    return jsonify({
        "respuesta": texto_respuesta,
        "fuentes": paginas,
        "contexto": contexto if mostrar_contexto else None
    })


if __name__ == "__main__":
    app.run(debug=False, port=5000)