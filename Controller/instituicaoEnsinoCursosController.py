from flask_restful import Resource

from Service.instituicaoEnsinoCursosService import InstituicaoEnsinoCursosService


class InstituicaoEnsinoCursosController(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoCursosService()

    def get(self, id_instituicao: int):
        cursos = self.service.listar_cursos(id_instituicao)
        if cursos is None:
            return {"erro": "Instituição de ensino não encontrada."}, 404

        return cursos, 200
