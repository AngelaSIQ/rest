from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def hello_world():
    return "hello world"


@app.route('/mensagem', methods=["GET"])
def listar_mensagem():
    return jsonify({
        "mensagens": [
            "Primeira mensagem",
            "Segunda mensagem"
            ]
        })


if __name__ == '__main__':
    app.run()        