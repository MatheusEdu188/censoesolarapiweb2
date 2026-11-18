
from Service.instituicaoEnsinoService import InstituicaoEnsinoService

from helpers.loggers import logger

from flask import request, Blueprint

from Model.instituicaoEnsino import InstituicaoEnsino






instituicao_ensino_bp = Blueprint(
    'instituicaoensino',
    __name__,
    url_prefix='/instituicoesEnsino'
)





@instituicao_ensino_bp.get("/")
def getAllInstituicoes():

    limit = request.args.get("limit", default=None, type=int)
    offset = request.args.get("offset", default=0, type=int)

    resultado = InstituicaoEnsinoService().getAll(
        limit=limit,
        offset=offset
    )

    logger.info("Listando os bagui das instituicoes")
    return resultado, 200








@instituicao_ensino_bp.get("/<int:id>")
def getByCoEntidadeInstituicoes(id):

    instituicao = InstituicaoEnsinoService().getById(id)

    if instituicao is None:
        return {
            "erro": "Instituição de ensino não encontrada"
        }, 404

    logger.info(f"Buscando instituicao")
    return instituicao, 200







@instituicao_ensino_bp.post("")
def postInstituicoes():

    dados = request.get_json()
    instituicao = InstituicaoEnsino.from_dict(dados)

    instituicao = InstituicaoEnsinoService().insert(instituicao)

    if instituicao is None:
        return {
            "erro": "Não foi possível inserir a instituição"
        }, 400

    logger.info("Adicionando instituicao")
    return instituicao, 201








@instituicao_ensino_bp.put("/<int:id>")
def putInstituicoes(id):

    dados = request.get_json()
    dados["id"] = id
    instituicao = InstituicaoEnsino.from_dict(dados)

    instituicao = InstituicaoEnsinoService().update(instituicao)

    if instituicao is None:
        return {
            "erro": "Instituição de ensino não encontrada"
        }, 404

    logger.info(f"Atualizando instituicao")
    return instituicao, 200








@instituicao_ensino_bp.delete("/<int:id>")
def deleteInstituicoes(id):

    resultado = InstituicaoEnsinoService().delete(id)

    if resultado is None:
        return {
            "erro": "Instituição de ensino não encontrada"
        }, 404

    logger.info(f"Deletando instituicao: {id}")
    return {"message": f"Instituição de ensino de id {id} deletada com sucesso"}, 200
