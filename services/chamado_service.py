from repositories.chamado_repository import ChamadoRepository

class ChamadoServices():
    @staticmethod
    def consulta_chamados(titulo = None, descricao = None, prioridade = None, status = None, tecnico = None, data_abertura = None, usuario_id = None):
        chamados = ChamadoRepository.consulta_todos(titulo = titulo, descricao = descricao, prioridade = prioridade, status = status, tecnico = tecnico, data_abertura = data_abertura, usuario_id = usuario_id)

        resultado = []

        for chamado in chamados:
            resultado.append({
                "id" : chamado.id,
                "titulo" : chamado.titulo,
                "descricao" : chamado.descricao,
                "prioridade" : chamado.prioridade,
                "status" : chamado.status,
                "tecnico" : chamado.tecnico,
                "data_abertura" : chamado.data_abertura,
                "usuario_id" : chamado.usuario_id    
            })

        return resultado
    
    @staticmethod
    def cadastra_chamado(**kwargs):
        chamado = ChamadoRepository.cadastrar_chamado(kwargs)
        return chamado
    
    @staticmethod
    def atualiza_chamado(id, **kwargs):
        chamado = ChamadoRepository.atualizar_chamado(id, kwargs)
        return chamado

    @staticmethod
    def exclui_chamado(id):
        chamado = ChamadoRepository.excluir_chamado(id)
        return chamado

    @staticmethod
    def ativa_chamado(id):
        chamado = ChamadoRepository.ativar_chamado(id)
        return chamado

    @staticmethod
    def desativa_chamado(id):
        chamado = ChamadoRepository.desativar_chamado(id)
        return chamado

    @staticmethod
    def gera_estatisticas():
        abertos = len(ChamadoServices.consulta_status_chamados("Aberto"))
        em_atendimento = len(ChamadoServices.consulta_status_chamados("Em atendimento"))
        encerrados = len(ChamadoServices.consulta_status_chamados("Encerrado"))
        estatisticas = {
            "chamados" : abertos + em_atendimento + encerrados,
            "abertos" : abertos,
            "em_atendimento": em_atendimento,
            "encerrados" : encerrados

        }
        return estatisticas

    @staticmethod
    def consulta_status_chamados(status):
        resultado = []
        chamados = ChamadoRepository.consulta_chamados_abertos(status)
        for chamado in chamados:
            resultado.append({
                "titulo" : chamado.titulo,
                "descricao" : chamado.descricao,
                "prioridade" : chamado.prioridade,
                "tecnico" : chamado.tecnico,  
                "status" : chamado.status,
                "data_abertura": chamado.data_abertura
            })

        return resultado
    
    @staticmethod
    def consulta_prioridade_alta():

        resultado = []
        chamados = ChamadoRepository.consulta_prioridade_alta()
        for chamado in chamados:
            resultado.append({
                "titulo" : chamado.titulo,
                "descricao" : chamado.descricao,
                "prioridade" : chamado.prioridade,
                "tecnico" : chamado.tecnico,  
                "status" : chamado.status,
                "data_abertura": chamado.data_abertura
            })

        return resultado