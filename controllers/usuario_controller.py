
from flask import request
from flask_restful import Resource
from psycopg2 import Error as DatabaseError

from services.usuario_service import UsuarioService

class UsuariosResource(Resource):

    def get(self):
        try:
            return UsuarioService().getAll(), 200

        except DatabaseError:
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500

    def post(self):
        dados = request.get_json(silent=True)

        if not isinstance(dados, dict):
            return {
                "mensagem": "Envie um JSON válido no corpo da requisição"
            }, 400

        campos = ("nome", "email", "cpf", "nascimento")

        faltantes = [
            campo for campo in campos
            if not dados.get(campo)
        ]

        if faltantes:
            return {
                "mensagem": "Campos obrigatórios ausentes",
                "campos": faltantes
            }, 400

        try:
            usuario = UsuarioService().insert(dados)

            return usuario, 201

        except DatabaseError:
            return {
                "mensagem": "Erro ao inserir usuário. Verifique email e CPF"
            }, 409


class UsuarioResource(Resource):

    def get(self, id):
        try:
            usuario = UsuarioService().getById(id)

            if usuario is None:
                return {
                    "mensagem": "Usuário não encontrado"
                }, 404

            return usuario, 200

        except DatabaseError:
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500

    def put(self, id):
        dados = request.get_json(silent=True)

        if not isinstance(dados, dict):
            return {
                "mensagem": "Envie um JSON válido no corpo da requisição"
            }, 400

        campos = ("nome", "email", "cpf", "nascimento")

        faltantes = [
            campo for campo in campos
            if not dados.get(campo)
        ]

        if faltantes:
            return {
                "mensagem": "Campos obrigatórios ausentes",
                "campos": faltantes
            }, 400

        try:
            usuario = UsuarioService().update(id, dados)

            if usuario is None:
                return {
                    "mensagem": "Usuário não encontrado"
                }, 404

            return usuario, 200

        except DatabaseError:
            return {
                "mensagem": "Erro ao atualizar usuário. Verifique email e CPF"
            }, 409

    def delete(self, id):
        try:
            removido = UsuarioService().delete(id)

            if not removido:
                return {
                    "mensagem": "Usuário não encontrado"
                }, 404

            return "", 204

        except DatabaseError:
            return {
                "mensagem": "Erro ao acessar o banco de dados"
            }, 500
