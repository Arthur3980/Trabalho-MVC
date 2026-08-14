from flask import jsonify, request


class UsuarioController():
    def valida_dados(dados):
        if not dados:
            return jsonify({"erro":"JSON inválido"}), 400
        if dados.get("chamados","").count > 5:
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
        chamados = request.args.get("chamados")
        #ASSOCIAR À FUNCAO NO SERVICES

    @staticmethod
    def cadastrar():
        dados = request.json
        valida_dados = UsuarioController.valida_dados(dados)
        if valida_dados is not True:
            return valida_dados
        
        #ASSOCIAR À FUNCAO NO SERVICES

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

        if not usuario:
            return jsonify({"Usuário não encontrado"})
        return jsonify({"mensagem": "Usuário atualizado",
        "id": usuario.id})
    
    @staticmethod
    def excluir(id):
        #ASSOCIAR À FUNCAO NO SERVICES
        if not usuario:
            return jsonify({"Usuário não encontrado"})
        return jsonify({"mensagem": "Usuário excluído",
        "id": usuario.id})
    
    @staticmethod
    def ativar(id):
        #ASSOCIAR À FUNCAO NO SERVICES
        if not usuario:
            return jsonify({"Usuario não encontrado"})
        return jsonify({"mensagem": "Usuario ativado",
        "id": usuario.id})
    
    @staticmethod
    def desativar(id):
        #ASSOCIAR À FUNCAO NO SERVICES
        if not usuario:
            return jsonify({"Usuario não encontrado"})
        return jsonify({"mensagem": "Usuario desativado",
        "id": usuario.id})
      