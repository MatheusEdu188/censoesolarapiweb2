from flask_cors import CORS
from flask_restful import Api

from Controller.indexController import index_bp
from Controller.instituicaoEnsinoController import instituicao_ensino_bp
from Controller.instituicaoEnsinoCursosController import (
    InstituicaoEnsinoCursosController,
)
from helpers.application import app


CORS(app)
app.register_blueprint(instituicao_ensino_bp)
app.register_blueprint(index_bp)

api = Api(app)
api.add_resource(
    InstituicaoEnsinoCursosController,
    "/instituicoes/<int:id_instituicao>/cursos",
)


def main():
    app.run(debug=app.config.get("DEBUG", False))


if __name__ == "__main__":
    main()
