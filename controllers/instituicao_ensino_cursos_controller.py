from functools import wraps
from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from helpers.database import db
from helpers.loggers import logger
from models.oferta_curso import CadastroOfertaSchema
from services.instituicao_ensino_cursos_service import (
    InstituicaoEnsinoCursosService, CursoConflito, CursoDadosInvalidos,
)




def tratar_erros(metodo):
    @wraps(metodo)
    def executar(*args, **kwargs):
        try:
            return metodo(*args, **kwargs)
        except ValidationError as erro:
            return {"mensagem": "Dados inválidos", "campos": erro.messages}, 400
        except CursoDadosInvalidos as erro:
            db.session.rollback()
            return {"mensagem": str(erro)}, 400
        except CursoConflito as erro:
            db.session.rollback()
            return {"mensagem": str(erro)}, 409
        except IntegrityError:
            db.session.rollback()
            logger.warning("Conflito de integridade na oferta de curso")
            return {"mensagem": "Conflito de dados"}, 409
        except SQLAlchemyError:
            db.session.rollback()
            logger.exception("Erro ao acessar o banco de dados")
            return {"mensagem": "Erro ao acessar o banco de dados"}, 500
    return executar


def ler_dados(partial=False):
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict) or not dados:
        raise ValidationError("Envie um objeto JSON não vazio")
    return CadastroOfertaSchema().load(dados, partial=partial)






class InstituicaoEnsinoCursosController(Resource):
    @tratar_erros
    def get(self, id):
        logger.info("Listando cursos da instituição %s", id)
        cursos = InstituicaoEnsinoCursosService().findById(id)
        if cursos is None:
            return {"mensagem": "Instituição de ensino não encontrada"}, 404
        return cursos, 200

    @tratar_erros
    def post(self, id):
        logger.info("Cadastrando curso da instituição %s", id)
        curso = InstituicaoEnsinoCursosService().insert(id, ler_dados())
        if curso is None:
            return {"mensagem": "Instituição de ensino não encontrada"}, 404
        return curso, 201





class InstituicaoEnsinoCursoController(Resource):
    @tratar_erros
    def get(self, id, curso_id):
        curso = InstituicaoEnsinoCursosService().getCurso(id, curso_id)
        if curso is None:
            return {"mensagem": "Instituição ou curso não encontrado"}, 404
        return curso, 200






    @tratar_erros
    def put(self, id, curso_id):
        logger.info("Atualizando curso %s da instituição %s", curso_id, id)
        curso = InstituicaoEnsinoCursosService().update(id, curso_id, ler_dados(partial=True))
        if curso is None:
            return {"mensagem": "Instituição ou curso não encontrado"}, 404
        return curso, 200





    def patch(self, id, curso_id):
        return self.put(id, curso_id)


















    @tratar_erros
    def delete(self, id, curso_id):
        logger.info("Removendo curso %s da instituição %s", curso_id, id)
        if not InstituicaoEnsinoCursosService().delete(id, curso_id):
            return {"mensagem": "Instituição ou curso não encontrado"}, 404
        return "", 204
