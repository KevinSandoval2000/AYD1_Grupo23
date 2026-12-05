
from flask import Flask, jsonify
from musica import kevin, alex, mauricio

app = Flask(__name__)

app.json.ensure_ascii = False
app.json.sort_keys = False


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "grupo": 23,
        "integrantes": [
            kevin.obtener_musica(),
            alex.obtener_musica(),
            mauricio.obtener_musica()
        ]
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
