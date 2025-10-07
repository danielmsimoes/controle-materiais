from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Inicializa a instância do banco
db = SQLAlchemy()

# ---------------------------
# TABELAS
# ---------------------------

class Grupo(db.Model):
    __tablename__ = 'grupos'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), unique=True, nullable=False)

    # Relações
    usuarios = db.relationship('Usuario', backref='grupo', lazy=True)
    materiais = db.relationship('Material', backref='grupo', lazy=True)

    def __repr__(self):
        return f"<Grupo {self.nome}>"


class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(200), nullable=False)
    perfil = db.Column(db.String(50), nullable=False)  # Admin ou Visualizador
    grupo_id = db.Column(db.Integer, db.ForeignKey('grupos.id'), nullable=True)

    # Relação com movimentações
    movimentacoes = db.relationship('Movimentacao', backref='usuario', lazy=True)

    def __repr__(self):
        return f"<Usuario {self.nome} - {self.perfil}>"


class Material(db.Model):
    __tablename__ = 'materiais'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(200))
    quantidade = db.Column(db.Integer, default=0)
    grupo_id = db.Column(db.Integer, db.ForeignKey('grupos.id'), nullable=True)

    # Relação com movimentações
    movimentacoes = db.relationship('Movimentacao', backref='material', lazy=True)

    def __repr__(self):
        return f"<Material {self.nome} - Qtde: {self.quantidade}>"


class Movimentacao(db.Model):
    __tablename__ = 'movimentacoes'
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(20), nullable=False)  # entrada ou saída
    quantidade = db.Column(db.Integer, nullable=False)
    data = db.Column(db.DateTime, default=datetime.utcnow)

    # Chaves estrangeiras
    material_id = db.Column(db.Integer, db.ForeignKey('materiais.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    def __repr__(self):
        return f"<Movimentacao {self.tipo} - {self.quantidade} ({self.data})>"
