from flask_restful import Api

from controllers.indexController import IndexResource, HealthResource
from controllers.instituicaoEnsinoController import InstituicoesResource, InstituicaoResource
from controllers.InstituicaoEnsinoCursosController import InstituicaoEnsinoCursosController, InstituicaoEnsinoCursoController
from controllers.indicadoresController import IndicadoresResource, MunicipioResumoResource

api = Api(prefix='/v1')
api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(InstituicaoEnsinoCursosController,"/instituicoesensino/<int:id>/cursos")

api.add_resource(InstituicaoEnsinoCursoController, "/instituicoesensino/<int:id>/cursos/<int:curso_id>")
api.add_resource(IndicadoresResource, "/instituicoesensino/indicadores")
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")
