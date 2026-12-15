from flask_restful import Api

from controllers.index_controller import IndexResource, HealthResource
from controllers.instituicao_ensino_controller import InstituicoesResource, InstituicaoResource
from controllers.instituicao_ensino_cursos_controller import InstituicaoEnsinoCursosController, InstituicaoEnsinoCursoController
from controllers.indicadores_controller import IndicadoresResource, MunicipioResumoResource

api = Api(prefix='/v1')
api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(InstituicaoEnsinoCursosController,"/instituicoesensino/<int:id>/cursos")

api.add_resource(InstituicaoEnsinoCursoController, "/instituicoesensino/<int:id>/cursos/<int:curso_id>")
api.add_resource(IndicadoresResource, "/instituicoesensino/indicadores")
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")
