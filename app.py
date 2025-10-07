from flask import Flask, jsonify, request, render_template
from models import db, Material, Movimentacao

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///materiais.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/materiais', methods=['GET'])
def listar_materiais():
    materiais = Material.query.all()
    return jsonify([{'id': m.id, 'nome': m.nome, 'quantidade': m.quantidade} for m in materiais])

@app.route('/materiais', methods=['POST'])
def adicionar_material():
    data = request.get_json()
    novo = Material(nome=data['nome'], quantidade=data['quantidade'])
    db.session.add(novo)
    db.session.commit()
    return jsonify({'mensagem': 'Material adicionado com sucesso!'})

@app.route('/movimentar', methods=['POST'])
def movimentar_material():
    data = request.get_json()
    material = Material.query.get(data['material_id'])
    if not material:
        return jsonify({'erro': 'Material não encontrado'}), 404

    tipo = data['tipo']
    quantidade = data['quantidade']

    if tipo == 'entrada':
        material.quantidade += quantidade
    elif tipo == 'saida':
        if material.quantidade < quantidade:
            return jsonify({'erro': 'Estoque insuficiente'}), 400
        material.quantidade -= quantidade
    else:
        return jsonify({'erro': 'Tipo inválido (use entrada/saida)'}), 400

    mov = Movimentacao(material_id=material.id, tipo=tipo, quantidade=quantidade)
    db.session.add(mov)
    db.session.commit()

    return jsonify({'mensagem': f'Movimentação de {tipo} registrada com sucesso!'})
