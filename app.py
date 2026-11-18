from helpers.application import app

from Controller.instituicaoEnsinoController import instituicao_ensino_bp
from Controller.indexController import index_bp

app.register_blueprint(instituicao_ensino_bp)
app.register_blueprint(index_bp)


def main():
    app.run(debug=app.config.get("DEBUG", False))


if __name__ == "__main__":
    main()