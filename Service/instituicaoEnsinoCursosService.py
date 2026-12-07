from Repository.instituicaoEnsinoRepository import InstituicaoEnsinoRepository


class InstituicaoEnsinoCursosService:
    def __init__(self, repository=None):
        self.repository = (
            repository
            if repository is not None
            else InstituicaoEnsinoRepository()
        )

    def listar_cursos(self, id_instituicao: int) -> list[dict] | None:
        return self.repository.listar_cursos(id_instituicao, ano_censo=2025)
