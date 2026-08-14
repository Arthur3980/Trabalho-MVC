from models.usuario import Usuario
from database import db

class UsuarioRepository():
    @staticmethod
    def consulta_todos(nome = None, email = None, setor = None, chamados = None):
        if nome: 
            return Usuario.query.filter(Usuario.nome.like(f"%{nome}%")).order_by(Usuario.nome).all()
        elif email:
            return Usuario.query.filter_by(email=email).order_by(Usuario.nome).all()
        elif setor:
            return Usuario.query.filter_by(setor=setor).order_by(Usuario.nome).all()
        elif chamados:
            return Usuario.query.filter_by(chamados=chamados).order_by(Usuario.nome).all()
        
    @staticmethod
    def consulta_um(usuario_id):
        return Usuario.query.filter_by(id=usuario_id).first()
    
    @staticmethod
    def cadastrar_usuario(dados):
        usuario = Usuario(
            nome = dados['nome'], 
            email = dados['email'],
            setor = dados['setor'],
            usuario = dados['usuario']
        )
        db.session.add(usuario)
        db.session.commit()
        return usuario
    
    @staticmethod
    def atualizar_usuario(id, dados):
        usuario = Usuario.query.filter_by(id=id).first()
        if not usuario:
            return None
        usuario.nome = dados['nome']
        usuario.descricao = dados['descricao']
        usuario.prioridade = dados['prioridade']
        usuario.status = dados['status']
        usuario.tecnico = dados['tecnico']
        usuario.data_abertura = dados['data_abertura']
        usuario.usuario_id = dados['usuario_id']

        db.session.commit()
        return usuario
    
    @staticmethod
    def excluir_usuario(id):
        usuario = Usuario.query.filter_by(id=id).first()
        if not usuario:
            return None
        db.session.delete(usuario)
        db.session.commit()
        return usuario

    @staticmethod
    def ativar_usuario(id):
        usuario = Usuario.query.filter_by(id=id).first()
        if not usuario:
            return None
        usuario.ativo = True
        db.session.commit()
        return usuario   

    @staticmethod
    def desativar_usuario(id):
        usuario = Usuario.query.filter_by(id=id).first()
        if not usuario:
            return None
        usuario.ativo = False
        db.session.commit()
        return usuario