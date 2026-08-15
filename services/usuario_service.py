from repositories.usuario_repository import UsuarioRepository

class UsuarioServices():
    @staticmethod
    def consulta_usuarios(nome = None, email = None, setor = None, chamados = None):
        usuarios = UsuarioRepository.consulta_todos(nome = nome, email = email, setor = setor, chamados=chamados)

        resultado = []

        for usuario in usuarios:
            resultado.append({
                "id" : usuario.id,
                "nome" : usuario.nome,
                "email" : usuario.email,
                "setor" : usuario.setor,
                # "chamados" : usuario.chamados    
            })

        return resultado
    
    @staticmethod
    def consulta_chamados(usuario_id = None):
        usuario = UsuarioRepository.consulta_um(usuario_id=usuario_id)

        resultado = []

        for chamado in usuario.chamados:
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
    def cadastra_usuario(**kwargs):
        usuario = UsuarioRepository.cadastrar_usuario(kwargs)
        return usuario
    
    @staticmethod
    def atualiza_usuario(id, **kwargs):
        usuario = UsuarioRepository.atualizar_usuario(id, kwargs)
        return usuario

    @staticmethod
    def exclui_usuario(id):
        usuario = UsuarioRepository.excluir_usuario(id)
        return usuario

    @staticmethod
    def ativa_usuario(id):
        usuario = UsuarioRepository.ativar_usuario(id)
        return usuario

    @staticmethod
    def desativa_usuario(id):
        usuario = UsuarioRepository.desativar_usuario(id)
        return usuario

    # @staticmethod
    # def gera_estatisticas():
    #     total = CusuarioRepository.conta_total_cusuarios()
    #     ativos = CusuarioRepository.conta_cusuarios_ativos()
    #     inativos = total - ativos
    #     cursos = CusuarioRepository.conta_cursos()
    #     estatisticas = {
    #         "total_cusuarios": total,
    #         "ativos": ativos,
    #         "inativos": inativos,
    #         "cursos": cursos
    #     }
    #     return estatisticas
