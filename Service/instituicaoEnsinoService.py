from Model.instituicaoEnsino import InstituicaoEnsino
from Repository.instituicoesEnsinoRepository import InstituicoesEnsinoRepository


class InstituicaoEnsinoService:
    def __init__(self):
        self.repository = InstituicoesEnsinoRepository()

    def getAll(self, limit=None, offset=0):
        instituicoes = self.repository.findAll(limit=limit, offset=offset)
        return [instituicao.to_dict() for instituicao in instituicoes]

    def getById(self, id):
        instituicao = self.repository.findByid(id)
        return instituicao.to_dict() if instituicao is not None else None

    def insert(self, instituicao: InstituicaoEnsino):
        resultado = self.repository.insert(instituicao)
        return resultado.to_dict() if resultado is not None else None

    def update(self, instituicao: InstituicaoEnsino):
        resultado = self.repository.update(instituicao)
        return resultado.to_dict() if resultado is not None else None

    def delete(self, id):
        resultado = self.repository.delete(id)
        return resultado.to_dict() if resultado is not None else None
