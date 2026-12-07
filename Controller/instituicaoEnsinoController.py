from flask import Blueprint, request

from Model.instituicaoEnsino import InstituicaoEnsino
from Service.instituicaoEnsinoService import InstituicaoEnsinoService
from helpers.loggers import logger


instituicao_ensino_bp = Blueprint(
    "instituicaoensino",
    __name__,
    url_prefix="/instituicoesEnsino",
)


@instituicao_ensino_bp.get("/")
def getAllInstituicoes():
    limit = request.args.get("limit", default=None, type=int)
    offset = request.args.get("offset", default=0, type=int)
    resultado = InstituicaoEnsinoService().getAll(limit=limit, offset=offset)
    logger.info("Listando instituições de ensino")
    return resultado, 200


@instituicao_ensino_bp.get("/<int:id>")
def getByCoEntidadeInstituicoes(id):
    instituicao = InstituicaoEnsinoService().getById(id)
    if instituicao is None:
        return {"erro": "Instituição de ensino não encontrada"}, 404

    logger.info("Buscando instituição de ensino")
    return instituicao, 200


@instituicao_ensino_bp.post("")
def postInstituicoes():
    dados = request.get_json()
    instituicao = InstituicaoEnsino.from_dict(dados)
    resultado = InstituicaoEnsinoService().insert(instituicao)
    if resultado is None:
        return {"erro": "Não foi possível inserir a instituição"}, 400

    logger.info("Adicionando instituição de ensino")
    return resultado, 201


@instituicao_ensino_bp.put("/<int:id>")
def putInstituicoes(id):
    dados = request.get_json()
    dados["id"] = id
    instituicao = InstituicaoEnsino.from_dict(dados)
    resultado = InstituicaoEnsinoService().update(instituicao)
    if resultado is None:
        return {"erro": "Instituição de ensino não encontrada"}, 404

    logger.info("Atualizando instituição de ensino")
    return resultado, 200


@instituicao_ensino_bp.delete("/<int:id>")
def deleteInstituicoes(id):
    resultado = InstituicaoEnsinoService().delete(id)
    if resultado is None:
        return {"erro": "Instituição de ensino não encontrada"}, 404

    logger.info("Deletando instituição: %s", id)
    return {
        "message": f"Instituição de ensino de id {id} deletada com sucesso"
    }, 200
