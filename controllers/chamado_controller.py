from flask import jsonify, request
from services.chamado_service import ChamadoServices
from services.usuario_service import UsuarioServices

class ChamadoController():
    def valida_dados(dados):
        if not dados:
            return jsonify({"erro":"JSON inválido"}), 400
        if len(dados.get("titulo","")) < 5:
            return jsonify({"erro":"Tamanho inválido, minimo 5 caracteres!"})
        if len(dados.get("descricao")) < 10:
            return jsonify({"erro":"Tamanho inválido, minimo 20 caracteres!"})
        prioridade = dados.get("prioridade")
        if prioridade not in ["Baixa" , "Media" , "Alta"]:
            return jsonify({"erro":"Insira um nível de prioridade válido!"})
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
        data_abertura = request.args.get("data_abertura")
        resultado = ChamadoServices.consulta_chamados(titulo = titulo, descricao = descricao, prioridade = prioridade, status = status, tecnico = tecnico, data_abertura = data_abertura)
        return jsonify(resultado)

    @staticmethod
    def cadastrar():
        dados = request.json
        valida_dados = ChamadoController.valida_dados(dados)
        if valida_dados is not True:
            return valida_dados
        resultado = UsuarioServices.consulta_chamados(usuario_id=dados["usuario_id"])
        chamados_nao_encerrados = [chamado for chamado in resultado if chamado["status"] != "Encerrado"]
        if len(chamados_nao_encerrados) >= 5 : 
            return jsonify({"erro":"Usuario possui qtde maxima de chamados abertos"})
        chamado = ChamadoServices.cadastra_chamado(
            titulo = dados["titulo"],
            descricao = dados["descricao"],
            prioridade = dados["prioridade"],
            tecnico = dados["tecnico"],
            usuario_id = dados["usuario_id"]
        )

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
        
        chamado = ChamadoServices.atualiza_chamado(
            id=id,
            titulo = dados["titulo"],
            descricao = dados["descricao"],
            prioridade = dados["prioridade"],
            tecnico = dados["tecnico"],
            )

        if not chamado:
            return jsonify({"erro":"Chamado não encontrado"})
        return jsonify({"mensagem": "Chamado atualizado",
        "id": chamado.id})
    
    @staticmethod
    def excluir(id):
        chamado = ChamadoServices.exclui_chamado(id)
        if not chamado:
            return jsonify({"erro":"Chamado não encontrado"})
        return jsonify({"mensagem": "Chamado excluído",
        "id": chamado.id})
    
    @staticmethod
    def ativar(id):
        chamado = ChamadoServices.ativa_chamado(id)
        if not chamado:
            return jsonify({"erro":"Chamado não encontrado"})
        if chamado == -1:
            return jsonify({"erro":"Transicao incorreta de status!"})
        
        return jsonify({"mensagem": "Chamado ativado",
        "id": chamado.id})
    
    @staticmethod
    def desativar(id):
        chamado = ChamadoServices.desativa_chamado(id)
        if not chamado:
            return jsonify({"erro":"Chamado não encontrado"})
        if chamado == -1:
            return jsonify({"erro":"Transicao incorreta de status!"})
        return jsonify({"mensagem": "Chamado desativado",
        "id": chamado.id})
    
    @staticmethod
    def listar_chamados_abertos():
        
        resultado = ChamadoServices.consulta_status_chamados("Aberto")
        return jsonify(resultado)
    
    @staticmethod
    def consulta_prioridade_alta():

        resultado = ChamadoServices.consulta_prioridade_alta()
        return jsonify(resultado)
    
    @staticmethod
    def estatisticas():
        estatisticas = ChamadoServices.gera_estatisticas()

        usuarios = UsuarioServices.consulta_usuarios(nome=None, email=None, setor=None)
        estatisticas ["usuarios"] = len(usuarios)

        return jsonify(estatisticas)