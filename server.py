from flask import Flask, request

app = Flask(__name__)

@app.route("/dato", methods=["POST"])
def recibir_dato():
    data = request.json
    print("Dato recibido:", data)
    return {"status": "ok"}

@app.route("/")
def home():
    return "Servidor Flask en Railway funcionando!"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080)
