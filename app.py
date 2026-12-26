"""
Local background remover
Backend en Flask que usa rembg (U^2-Net / BiRefNet).

USO LOCAL. Todo se procesa en tu maquina, las imagenes no salen de tu PC.
"""

import io
import os
from pathlib import Path

from flask import Flask, request, jsonify, send_file, render_template

from rembg import remove, new_session
from PIL import Image

BASE_DIR = Path(__file__).parent
app = Flask(__name__, static_folder="static", template_folder="static")

# Limite de subida: 25 MB
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024

# Modelos disponibles en rembg.
# - isnet-general-use: muy buena calidad general
# - birefnet-general: maxima calidad (mas pesado/lento)
# - u2net: clasico, rapido
SESSIONS = {}

def get_session(model_name):
    if model_name not in SESSIONS:
        SESSIONS[model_name] = new_session(model_name)
    return SESSIONS[model_name]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/remove", methods=["POST"])
def api_remove():
    if "image" not in request.files:
        return jsonify({"error": "No se ha enviado ninguna imagen."}), 400

    file = request.files["image"]
    if not file.filename:
        return jsonify({"error": "Archivo vacio."}), 400

    model = request.form.get("model", "isnet-general-use")
    if model not in {"isnet-general-use", "birefnet-general", "u2net"}:
        model = "isnet-general-use"

    try:
        input_bytes = file.read()
        input_img = Image.open(io.BytesIO(input_bytes)).convert("RGBA")

        session = get_session(model)
        output_img = remove(
            input_img,
            session=session,
            alpha_matting=True,            # bordes mas limpios
            alpha_matting_foreground_threshold=270,
            alpha_matting_background_threshold=20,
            alpha_matting_erode_size=11,
        )

        buf = io.BytesIO()
        output_img.save(buf, format="PNG")
        buf.seek(0)
        return send_file(buf, mimetype="image/png", as_attachment=False)

    except Exception as e:  # noqa: BLE001
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("\n  Local Background Remover")
    print("  Abre http://localhost:8001 en tu navegador\n")
    app.run(host="127.0.0.1", port=8001, debug=False)
