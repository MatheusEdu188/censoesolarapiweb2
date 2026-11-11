<<<<<<< HEAD
from Repository.instituicoesEnsinoRepository import InstituicoesEnsinoRepository
from Model.instituicaoEnsino import InstituicaoEnsino
=======
from repositories.instituicoesEnsinoRepository import InstituicoesEnsinoRepository
from models.instituicaoEnsino import InstituicaoEnsino
>>>>>>> ef06060 (feat: initial commit)

class InstituicaoEnsinoService:

    def __init__(self):
        self.repository = InstituicoesEnsinoRepository()

<<<<<<< HEAD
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
=======
    def getAll(self):
        lista = self.repository.findAll()

        return [ item.to_dict() for item in lista ]

    def getById(self, id):
        instituicao = self.repository.findByid( 
            id
        )

        return instituicao.to_dict()

    def insert(self, instituicao: InstituicaoEnsino):
        ie: InstituicaoEnsino = self.repository.insert(instituicao)
        ie_dict = ie.to_dict()
        return ie_dict

    def update(self, instituicao: InstituicaoEnsino):
        ie = self.repository.update(instituicao)
        ie_dict = ie.to_dict()
        
        return ie_dict
    
    def delete(self, instituicao: InstituicaoEnsino):
        ie = self.repository.delete(instituicao)
        
        return {"DELETE": ie.__str__()}
>>>>>>> ef06060 (feat: initial commit)
