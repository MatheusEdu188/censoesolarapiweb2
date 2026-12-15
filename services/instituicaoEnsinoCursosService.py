from repositories.instituicoesEnsinoRepository import InstituicaoEnsinoRepository
from repositories.ofertaCursoRepository import OfertaCursoRepository
from models.ofertaCurso import OfertaCursoResponseSchema, OfertaCursoSchema


class CursoConflito(Exception):
    pass


class CursoDadosInvalidos(Exception):
    pass


class InstituicaoEnsinoCursosService:
    def __init__(self):
        self.instituicao_repository = InstituicaoEnsinoRepository()
        self.repository = OfertaCursoRepository()
        self.response_schema = OfertaCursoResponseSchema()

    def findById(self, id):
        if self.instituicao_repository.findById(id) is None:
            return None
        return OfertaCursoResponseSchema(many=True).dump(self.repository.findAll(id))

    def getCurso(self, id, curso_id):
        if self.instituicao_repository.findById(id) is None:
            return None
        oferta = self.repository.findById(id, curso_id)
        return self.response_schema.dump(oferta) if oferta else None

    def _resolverCurso(self, dados):
        codigo = dados['co_curso_educ_profissional']
        curso = self.repository.findCursoByCodigo(codigo)
        campos = {k: v for k, v in dados.items() if k not in OfertaCursoSchema().fields}
        if curso is None:
            if not campos.get('no_curso_educ_profissional'):
                raise CursoDadosInvalidos('Informe o nome para cadastrar um novo curso')
            return self.repository.criarCurso(campos)
        if curso.deleted_at is not None:
            raise CursoConflito('Curso removido do catálogo')
        for campo, valor in campos.items():
            if getattr(curso, campo) != valor:
                raise CursoConflito('Os dados do curso divergem do catálogo compartilhado')
        return curso

    def insert(self, id, dados):
        if self.instituicao_repository.findById(id) is None:
            return None
        curso = self._resolverCurso(dados)
        if self.repository.findById(id, curso.id) is not None:
            raise CursoConflito('Curso já cadastrado nesta instituição')
        quantidades = {k: v for k, v in dados.items() if k in OfertaCursoSchema().fields}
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
        elif any(k not in OfertaCursoSchema().fields for k in dados):
            raise CursoDadosInvalidos('Informe o código do curso para alterar o vínculo')
        quantidades = {k: v for k, v in dados.items() if k in OfertaCursoSchema().fields}
        return self.response_schema.dump(self.repository.update(oferta, quantidades, curso_novo))

    def delete(self, id, curso_id):
        if self.instituicao_repository.findById(id) is None:
            return False
        oferta = self.repository.findById(id, curso_id)
        if oferta is None:
            return False
        self.repository.delete(oferta)
        return True
