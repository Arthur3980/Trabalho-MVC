from flask import jsonify, request


class ChamadoController():
    def valida_dados(dados):
        if not dados:
            return jsonify({"erro":"JSON inválido"}), 400
        if len(dados.get("Titulo","")) < 5:
            return jsonify({"Tamanho inválido, minimo 5 caracteres!"})
        if len(dados.get("Descricao")) < 10:
            return jsonify({"Tamanho inválido, minimo 20 caracteres!"})
        prioridade = dados.get("Prioridade")
        if prioridade != "Baixa" and "Media" and "Alta":
            return jsonify({"Insira um nível de prioridade válido!"})
        return True
    
    @staticmethod
    def index():
        return "Hello World"
    
    @staticmethod
    def listar():
        titulo = request.args.get("titulo")
        descricao = request.args.get("descricao")
        prioridade = request.args.get("prioridade")
        status = request.args.get("status")
        tecnico = request.args.get("tecnico")
        data_abertura = request.args.get("abertura")
        #ASSOCIAR À FUNCAO NO SERVICES

    @staticmethod
    def cadastrar():
        dados = request.json
        valida_dados = ChamadoController.valida_dados(dados)
        if valida_dados is not True:
            return valida_dados
        
        #ASSOCIAR À FUNCAO NO SERVICES

        return jsonify({
            "mensagem":"Seu chamado foi registrado com sucesso!",
            "id": chamado.id
            })
    
    @staticmethod
    def atualizar(id):
        dados = request.json
        valida_dados = ChamadoController.valida_dados(dados)
        if valida_dados is not True:
            return valida_dados
        
        #ASSOCIAR À FUNCAO NO SERVICES

        if not chamado:
            return jsonify({"Chamado não encontrado"})
        return jsonify({"mensagem": "Chamado atualizado",
        "id": chamado.id})
    
    @staticmethod
    def excluir(id):
        #ASSOCIAR À FUNCAO NO SERVICES
        if not chamado:
            return jsonify({"Chamado não encontrado"})
        return jsonify({"mensagem": "Chamado excluído",
        "id": chamado.id})
    
    @staticmethod
    def ativar(id):
        #ASSOCIAR À FUNCAO NO SERVICES
        if not chamado:
            return jsonify({"Chamado não encontrado"})
        return jsonify({"mensagem": "Chamado ativado",
        "id": chamado.id})
    
    @staticmethod
    def desativar(id):
        #ASSOCIAR À FUNCAO NO SERVICES
        if not chamado:
            return jsonify({"Chamado não encontrado"})
        return jsonify({"mensagem": "Chamado desativado",
        "id": chamado.id})
      