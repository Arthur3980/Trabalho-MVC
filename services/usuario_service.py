from repositories.usuario_repository import UsuarioRepository

class UsuarioServices():
    @staticmethod
    def consulta_usuarios(nome = None, email = None, setor = None, usuarios = None):
        usuarios = UsuarioRepository.consulta_todos(nome = nome, email = email, setor = setor, usuarios = usuarios)

        resultado = []

        for usuario in usuarios:
            resultado.append({
                "id" : usuario.id,
                "nome" : usuario.nome,
                "email" : usuario.email,
                "setor" : usuario.setor,
                "usuarios" : usuario.usuarios    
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
