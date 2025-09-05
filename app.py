from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calcular", methods=["POST"])
def calcular():
    dados = request.get_json()
    try:
        V = float(dados["voltagem"])
        R = float(dados["resistencia"])
        if R == 0:
            return jsonify({"erro": "Resistência não pode ser zero."}), 400
        I = V / R
        return jsonify({"corrente": round(I, 2)})
    except Exception as e:
        return jsonify({"erro": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)


