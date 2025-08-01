from flask import Flask, jsonify, request 
from personagens import Personagens

app = Flask(__name__)

#Consultar(Toda a lista)
@app.route('/personagens', methods=['GET'])
def obter_personagens():
    return jsonify(Personagens)

#Consultar (Personagens por ID)
@app.route('/personagens/<int:id>', methods=['GET'])
def obter_personagens_por_ID(id):
    for personagens in Personagens:
        if personagens.get('id') == id:
           return jsonify(personagens)

 #Editar  lista       
@app.route('/personagens/<int:id>', methods=['PUT'])
def editar_personagem_por_ID(id):
    personagens_alterado= request.get_json()
    for indece,personagens in enumerate(Personagens):
        if personagens.get('id') == id:
            Personagens[indece].update(personagens_alterado)
            return jsonify(Personagens[indece])
        
# Alocar personagem
@app.route('/personagens', methods=['POST'])
def incluir_novo_personagem():
    novo_personagem = request.get_json()    
    Personagens.append(novo_personagem)

    return jsonify(Personagens)

# Excluir
@app.route('/personagens/<int:id>', methods=['DELETE'])
def excluir_personagem(id):
    for indece, personagem in enumerate(Personagens):
        if personagem.get('id') == id:
            del Personagens[indece]
    return jsonify(Personagens)
        
app.run(port=9294, host='localhost', debug=True)