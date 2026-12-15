from repositories.usuario_repository import UsuarioRepository
from models.usuario import Usuario


class UsuarioService:

    def __init__(self):
        self.repository = UsuarioRepository()

    def getAll(self):
        lista = self.repository.findAll()
        return [item.to_dict() for item in lista]

    def getById(self, id):
        usuario = self.repository.findById(id)
        return usuario.to_dict() if usuario else None

    def insert(self, usuario: Usuario):
        return self.repository.insert(usuario).to_dict()

    def update(self, usuario: Usuario):
        return self.repository.update(usuario).to_dict()

    def delete(self, usuario: Usuario):
        user = self.repository.delete(usuario)
        return {"DELETE": user.__str__()}
