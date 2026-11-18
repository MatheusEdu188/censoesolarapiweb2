from Repository.instituicoesEnsinoRepository import InstituicoesEnsinoRepository
from Model.instituicaoEnsino import InstituicaoEnsino

class InstituicaoEnsinoService:

    def __init__(self):
        self.repository = InstituicoesEnsinoRepository()

    def getAll(self, limit=None, offset=0):
        lista = self.repository.findAll(limit=limit, offset=offset)
        return [item.to_dict() for item in lista]

    def getById(self, id):
        instituicao = self.repository.findByid(id)
        return instituicao.to_dict() if instituicao is not None else None

    def insert(self, instituicao: InstituicaoEnsino):
        ie = self.repository.insert(instituicao)
        return ie.to_dict() if ie is not None else None

    def update(self, instituicao: InstituicaoEnsino):
        ie = self.repository.update(instituicao)
        return ie.to_dict() if ie is not None else None
    
    def delete(self, id):
        ie = self.repository.delete(id)
        return ie.to_dict() if ie is not None else None
