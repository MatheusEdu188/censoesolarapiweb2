
from repositories.instituicoes_ensino_repository import InstituicaoEnsinoRepository
from models.instituicao_ensino import InstituicaoEnsinoResponseSchema


class InstituicaoEnsinoService:

    def __init__(self):
        self.repository = InstituicaoEnsinoRepository()
        self.output_schema = InstituicaoEnsinoResponseSchema()
        self.output_many_schema = InstituicaoEnsinoResponseSchema(many=True)

    def _serialize(self, instituicao):
        if instituicao is None:
            return None
        return self.output_schema.dump(instituicao)

    def getAll(self, page=1, per_page=10):
        lista = self.repository.findAll(page, per_page)

        return {
            "data": self.output_many_schema.dump(lista),
            "pagination": {
                "page": page,
                "per_page": per_page
            }
        }

    def getById(self, id):
        return self._serialize(self.repository.findById(id))

    def insert(self, dados):
        return self._serialize(self.repository.insert(dados))

    def update(self, id, dados):
        return self._serialize(self.repository.update(id, dados))

    def delete(self, id):
        return self.repository.delete(id)

    def indicadores(self, co_uf):
        return self.repository.indicadores(co_uf)

    def resumoMunicipio(self, co_municipio):
        return self.repository.resumoMunicipio(co_municipio)
