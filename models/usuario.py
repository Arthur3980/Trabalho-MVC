from database import db

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    setor = db.Column(db.String(40), nullable=False) #pode tirar o nullable
    chamados = db.relationship('Chamado', backref='author', lazy=True, passive_deletes=True)