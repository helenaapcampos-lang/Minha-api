from flask import Flask, jsonify
import urllib.request, json

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"mensagem": "API de CEP funcionando!"})

@app.route("/cep/<cep>")
def buscar_cep(cep):
    try:
        url = f"https://viacep.com.br/ws/{cep}/json/"
        with urllib.request.urlopen(url) as resposta:
            dados = json.loads(resposta.read())
        return jsonify(dados)
    except:
        return jsonify({"erro": "CEP nao encontrado"}), 404

if __name__ == "__main__":
    app.run()
