from flask import jsonify, request
from services.usuario_service import UsuarioServices


class UsuarioController():
    def valida_dados(dados):
        if not dados:
            return jsonify({"erro":"JSON inválido"}), 400
        if len(dados.get("chamados",[])) > 5:
            return jsonify({"Já possui muitos chamados abertos!"}), 400
        return True
    
    @staticmethod
    def index():
        return "Hello World"
    
    @staticmethod
    def listar():
        nome = request.args.get("nome")
        email = request.args.get("email")
        setor = request.args.get("setor")
        #chamados = request.args.get("chamados")
        resultado = UsuarioServices.consulta_usuarios(nome=nome, email=email, setor=setor)
        return jsonify(resultado)

    def listar_chamados(id):
        #chamados = request.args.get(id)
        resultado = UsuarioServices.consulta_chamados(usuario_id=id)
        return jsonify(resultado)
    
    @staticmethod
    def cadastrar():
        dados = request.json
        valida_dados = UsuarioController.valida_dados(dados)
        if valida_dados is not True:
            return valida_dados
        

        usuario = UsuarioServices.cadastra_usuario(
            nome=dados["nome"],
            email=dados["email"],
            setor=dados["setor"],
            #chamados=dados["chamados"]
        )

        return jsonify({
            "mensagem":"Usuário registrado com sucesso!",
            "id": usuario.id
            })
    
    @staticmethod
    def atualizar(id):
        dados = request.json
        valida_dados = UsuarioController.valida_dados(dados)
        if valida_dados is not True:
            return valida_dados
        
        #ASSOCIAR À FUNCAO NO SERVICES
        usuario = UsuarioServices.atualiza_usuario(
            id=id,
            nome=dados["nome"],
            email=dados["email"],
            setor=dados["setor"],
            # chamados=dados("chamados")
        )

        if not usuario:
            return jsonify({"Usuário não encontrado"})
        return jsonify({"mensagem": "Usuário atualizado",
        "id": usuario.id})
    
    @staticmethod
    def excluir(id):
        usuario = UsuarioServices.exclui_usuario(id)
        if not usuario:
            return jsonify({"Usuário não encontrado"})
        return jsonify({"mensagem": "Usuário excluído",
        "id": usuario.id})
    
    @staticmethod
    def ativar(id):
        usuario = UsuarioServices.ativa_usuario(id)
        if not usuario:
            return jsonify({"Usuario não encontrado"})
        return jsonify({"mensagem": "Usuario ativado",
        "id": usuario.id})
    
    @staticmethod
    def desativar(id):
        usuario = UsuarioServices.desativa_usuario(id)
        if not usuario:
            return jsonify({"Usuario não encontrado"})
        return jsonify({"mensagem": "Usuario desativado",
        "id": usuario.id})
      