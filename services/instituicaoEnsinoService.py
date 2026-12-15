
from repositories.instituicoesEnsinoRepository import InstituicaoEnsinoRepository
from models.instituicaoEnsino import InstituicaoEnsinoResponseSchema


class InstituicaoEnsinoService:

    def __init__(self):
        self.repository = InstituicaoEnsinoRepository()

        self.output_schema = InstituicaoEnsinoResponseSchema()
        self.output_many_schema = InstituicaoEnsinoResponseSchema(many=True)

    def getAll(self, page=1, per_page=10):
        lista = self.repository.findAll(page, per_page)

        return {
            "data": self.output_many_schema.dump(lista),
            "pagination": {
                "page": page,
                "per_page": per_page
            }
        }

    def insert(self, dados):
        instituicao = self.repository.insert(dados)

        if instituicao is None:
            return None

        return self.output_schema.dump(instituicao)

    def getById(self, id):
        instituicao = self.repository.findById(id)

        if instituicao is None:
            return None

        return self.output_schema.dump(instituicao)

    def update(self, id, dados):
        instituicao = self.repository.update(id, dados)

        if instituicao is None:
            return None

        return self.output_schema.dump(instituicao)

    def delete(self, id):
        return self.repository.delete(id)


    def indicadores(self, co_uf):
        return self.repository.indicadores(co_uf)

    def resumoMunicipio(self, co_municipio):
        return self.repository.resumoMunicipio(co_municipio)
