from flask import request
from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError
from helpers.database import db
from helpers.loggers import logger
from services.instituicao_ensino_service import InstituicaoEnsinoService


class IndicadoresResource(Resource):
    def get(self):
        co_uf = request.args.get("co_uf", type=int)
        if co_uf not in {11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53}:
            return {"mensagem": "Informe um código de UF válido em co_uf"}, 400
        try:
            logger.info("Consultando indicadores da UF %s", co_uf)
            return InstituicaoEnsinoService().indicadores(co_uf), 200
        except SQLAlchemyError:
            db.session.rollback()
            logger.exception("Erro ao consultar indicadores")
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500


class MunicipioResumoResource(Resource):
    def get(self, id):
        if not 1000000 <= id <= 9999999:
            return {"mensagem": "Informe o código IBGE de sete dígitos do município"}, 400
        try:
            logger.info("Consultando resumo do município %s", id)
            return InstituicaoEnsinoService().resumoMunicipio(id), 200
        except SQLAlchemyError:
            db.session.rollback()
            logger.exception("Erro ao consultar município") 
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500
