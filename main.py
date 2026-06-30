from flask import Flask, jsonify, request

app = Flask(__name__)

#Rota de Boas Vindas
@app.route('/BoasVindas', methods=['GET'])
def boas_vindas():
    response = {"status": 'Rota de api de tarefas criadas com sucesso!'}
    return jsonify(response), 200

#Rota de Saudacao

@app.route('/saudacao/<nome_usuario>', methods=['GET'])
def saudacao(nome_usuario):
    response = {
        "Nome_do_usuario": nome_usuario,
        "mensagem": f"Olá, {nome_usuario}! Seja bem vindo a nossa Api de tarefas!"
    }
    return jsonify(response), 200

# Criando rota Post

@app.route('/notificar', methods=['POST'])
def enviar_notificacao():
    global notification
    data = request.get_json()
    notificacao = Notification(data['titulo'], data['conteudo'])
    return jsonify({"titulo": notificacao.titulo, "conteudo": notificacao.conteudo}), 200

@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    product = {
        "name": data["name"],
        "price": data["price"]
    }
    return jsonify(product), 200



if __name__ == '__main__':
    app.run(debug=True)