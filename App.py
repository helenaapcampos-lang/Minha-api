from flask import Flask, jsonify
import urllib.request, json


from flask import Flask, jsonify, request
import urllib.request, json

app = Flask(__name__)

# SUA CHAVE SECRETA - só quem pagou vai ter essa
CHAVE_VALIDA = "HELENA123"

@app.route("/")
def home():
    return jsonify({"mensagem": "API de CEP funcionando - use ?chave=SUA_CHAVE"})

@app.route("/cep/<cep>")
def buscar_cep(cep):
    # Verifica a chave
    chave = request.args.get("chave")
    if chave != CHAVE_VALIDA:
        return jsonify({"erro": "Chave invalida. Compre sua chave para usar a API"}), 401

    try:
        url = f"https://viacep.com.br/ws/{cep}/json/"
        with urllib.request.urlopen(url) as resposta:
            dados = json.loads(resposta.read())
            return jsonify(dados)
    except:
        return jsonify({"erro": "CEP nao encontrado"}), 404

if __name__ == "__main__":
    app.run()
