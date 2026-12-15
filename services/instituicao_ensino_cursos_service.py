from repositories.instituicoes_ensino_repository import InstituicaoEnsinoRepository
from repositories.oferta_curso_repository import OfertaCursoRepository
from models.oferta_curso import OfertaCursoResponseSchema, OfertaCursoSchema


class CursoConflito(Exception):
    pass


class CursoDadosInvalidos(Exception):
    pass


class InstituicaoEnsinoCursosService:
    def __init__(self):
        self.instituicao_repository = InstituicaoEnsinoRepository()
        self.repository = OfertaCursoRepository()
        self.input_schema = OfertaCursoSchema()
        self.response_schema = OfertaCursoResponseSchema()
        self.response_many_schema = OfertaCursoResponseSchema(many=True)

    def _resolverCurso(self, dados):
        codigo = dados['co_curso_educ_profissional']
        curso = self.repository.findCursoByCodigo(codigo)
        campos = {
            chave: valor
            for chave, valor in dados.items()
            if chave not in self.input_schema.fields
        }

        if curso is None:
            if not campos.get('no_curso_educ_profissional'):
                raise CursoDadosInvalidos('Informe o nome para cadastrar um novo curso')
            return self.repository.criarCurso(campos)

        if curso.deleted_at is not None:
            raise CursoConflito('Curso removido do catálogo')

        if any(
            getattr(curso, campo) != valor
            for campo, valor in campos.items()
        ):
            raise CursoConflito('Os dados do curso divergem do catálogo compartilhado')

        return curso

    def findById(self, id):
        if self.instituicao_repository.findById(id) is None:
            return None
        return self.response_many_schema.dump(self.repository.findAll(id))

    def getCurso(self, id, curso_id):
        if self.instituicao_repository.findById(id) is None:
            return None

        oferta = self.repository.findById(id, curso_id)
        return self.response_schema.dump(oferta) if oferta else None

    def insert(self, id, dados):
        if self.instituicao_repository.findById(id) is None:
            return None

        curso = self._resolverCurso(dados)
        if self.repository.findById(id, curso.id) is not None:
            raise CursoConflito('Curso já cadastrado nesta instituição')

        quantidades = {
            chave: valor
            for chave, valor in dados.items()
            if chave in self.input_schema.fields
        }
        oferta = self.repository.salvarOferta(id, curso, quantidades)
        return self.response_schema.dump(oferta)

    def update(self, id, curso_id, dados):
        if self.instituicao_repository.findById(id) is None:
            return None

        oferta = self.repository.findById(id, curso_id)
        if oferta is None:
            return None

        curso_novo = None
        if 'co_curso_educ_profissional' in dados:
            curso_novo = self._resolverCurso(dados)
            if curso_novo.id != curso_id and self.repository.findById(id, curso_novo.id):
                raise CursoConflito('Curso já cadastrado nesta instituição')
        elif any(chave not in self.input_schema.fields for chave in dados):
            raise CursoDadosInvalidos('Informe o código do curso para alterar o vínculo')

        quantidades = {
            chave: valor
            for chave, valor in dados.items()
            if chave in self.input_schema.fields
        }
        return self.response_schema.dump(self.repository.update(oferta, quantidades, curso_novo))

    def delete(self, id, curso_id):
        if self.instituicao_repository.findById(id) is None:
            return False
        oferta = self.repository.findById(id, curso_id)
        if oferta is None:
            return False
        self.repository.delete(oferta)
        return True
