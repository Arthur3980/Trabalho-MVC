from models.chamado import Chamado
from database import db

class ChamadoRepository():
    @staticmethod
    def consulta_todos(titulo = None, descricao = None, prioridade = None, status = None, tecnico = None, data_abertura = None, usuario_id = None):
        if titulo: 
            return Chamado.query.filter(Chamado.titulo.like(f"%{titulo}%")).order_by(Chamado.titulo).all()
        elif descricao:
            return Chamado.query.filter_by(descricao=descricao).order_by(Chamado.titulo).all()
        elif prioridade:
            return Chamado.query.filter_by(prioridade=prioridade).order_by(Chamado.titulo).all()
        elif status:
            return Chamado.query.filter_by(status=status).order_by(Chamado.titulo).all()
        elif tecnico:
            return Chamado.query.filter_by(tecnico=tecnico).order_by(Chamado.titulo).all()
        elif data_abertura:
            return Chamado.query.filter_by(data_abertura=data_abertura).order_by(Chamado.titulo).all()
        elif usuario_id:
            return Chamado.query.filter_by(usuario_id=usuario_id).order_by(Chamado.titulo).all()
        
        else:
            return Chamado.query.order_by(Chamado.titulo).all()
        
    @staticmethod
    def consulta_um(chamado_id):
        return Chamado.query.filter_by(id=chamado_id).first()
    
    @staticmethod
    def cadastrar_chamado(dados):
        chamado = Chamado(
            titulo = dados['titulo'],
            descricao = dados['descricao'],
            prioridade = dados['prioridade'],
            # status = dados['status'],
            tecnico = dados['tecnico'],
            # data_abertura = dados['data_abertura'],
            usuario_id = dados['usuario_id']
        )
        db.session.add(chamado)
        db.session.commit()
        return chamado
    
    @staticmethod
    def atualizar_chamado(id, dados):
        chamado = Chamado.query.filter_by(id=id).first()
        if not chamado:
            return None
        chamado.titulo = dados['titulo']
        chamado.descricao = dados['descricao']
        chamado.prioridade = dados['prioridade']
        chamado.tecnico = dados['tecnico']
        # chamado.usuario_id = dados['usuario_id']

        db.session.commit()
        return chamado
    
    @staticmethod
    def excluir_chamado(id):
        chamado = Chamado.query.filter_by(id=id).first()
        if not chamado:
            return None
        db.session.delete(chamado)
        db.session.commit()
        return chamado

    @staticmethod
    def ativar_chamado(id):
        chamado = Chamado.query.filter_by(id=id).first()
        if not chamado:
            return None
        if chamado.status != "Aberto":
            return -1
        chamado.status = "Em atendimento"
        db.session.commit()
        return chamado   

    @staticmethod
    def desativar_chamado(id):
        chamado = Chamado.query.filter_by(id=id).first()
        if not chamado:
            return None
        if chamado.status != "Em atendimento":
            return -1
        chamado.status = "Encerrado"
        db.session.commit()
        return chamado
    
    @staticmethod
    def consulta_chamados_abertos(status):
        return Chamado.query.filter_by(status = status).all()
    
    @staticmethod
    def consulta_prioridade_alta():
        return Chamado.query.filter_by(prioridade = "Alta").all()