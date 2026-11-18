from flask import Blueprint


index_bp = Blueprint("index", __name__)


@index_bp.get("/")
def index():
    return {"versao": "0.0.1"}, 200


@index_bp.get("/health")
def health():
    return {"health": "ok"}, 200
