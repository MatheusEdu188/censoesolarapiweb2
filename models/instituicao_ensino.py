from datetime import datetime

from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from helpers.database import db


class InstituicaoEnsino(db.Model):
    __tablename__ = "tb_instituicao_ensino"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    no_entidade: Mapped[str] = mapped_column(Text)
    no_uf: Mapped[str] = mapped_column(Text)
    sg_uf: Mapped[str] = mapped_column(Text)
    no_municipio: Mapped[str] = mapped_column(Text)
    co_entidade: Mapped[int] = mapped_column(Integer, unique=True)
    co_uf: Mapped[int] = mapped_column(Integer)
    co_municipio: Mapped[int] = mapped_column(Integer)
    nu_ano_censo: Mapped[int] = mapped_column(Integer)
    no_mesorregiao: Mapped[str | None] = mapped_column(Text)
    no_microrregiao: Mapped[str | None] = mapped_column(Text)
    no_regiao: Mapped[str | None] = mapped_column(Text)
    co_mesorregiao: Mapped[int | None] = mapped_column(Integer)
    co_microrregiao: Mapped[int | None] = mapped_column(Integer)
    co_regiao: Mapped[int | None] = mapped_column(Integer)
    qt_mat_bas: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_inf: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_fund: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_med: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_prof: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_eja: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_esp: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    in_internet: Mapped[int | None] = mapped_column(Integer)
    in_biblioteca: Mapped[int | None] = mapped_column(Integer)
    in_laboratorio_informatica: Mapped[int | None] = mapped_column(Integer)
    in_quadra_esportes: Mapped[int | None] = mapped_column(Integer)
    in_acessibilidade: Mapped[int | None] = mapped_column(Integer)
    in_agua_potavel: Mapped[int | None] = mapped_column(Integer)
    in_esgoto_inexistente: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class InstituicaoEnsinoSchema(Schema):

    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(
            min=1,
            max=255
        )
    )

    co_entidade = fields.Int(
        required=True,
        validate=validate.Range(
            min=0
        )
    )

    no_uf = fields.Str(
        required=True,
        validate=validate.Length(
            min=1,
            max=255
        )
    )

    sg_uf = fields.Str(
        required=True,
        validate=validate.Length(
            min=2,
            max=2
        )
    )

    co_uf = fields.Int(
        required=True,
        validate=validate.Range(
            min=0
        )
    )

    no_municipio = fields.Str(
        required=True,
        validate=validate.Length(
            min=1,
            max=255
        )
    )

    co_municipio = fields.Int(
        required=True,
        validate=validate.Range(
            min=0
        )
    )

    no_mesorregiao = fields.Str(
        allow_none=True,
        validate=validate.Length(
            max=255
        )
    )

    co_mesorregiao = fields.Int(
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    no_microrregiao = fields.Str(
        allow_none=True,
        validate=validate.Length(
            max=255
        )
    )

    co_microrregiao = fields.Int(
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    nu_ano_censo = fields.Int(required=True, validate=validate.Equal(2025))

    no_regiao = fields.Str(
        allow_none=True,
        validate=validate.Length(
            max=255
        )
    )

    co_regiao = fields.Int(
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_bas = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_inf = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_fund = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_med = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_prof = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_eja = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    qt_mat_esp = fields.Int(
        load_default=0,
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    in_internet = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))
    in_biblioteca = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))
    in_laboratorio_informatica = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))
    in_quadra_esportes = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))
    in_acessibilidade = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))
    in_agua_potavel = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))
    in_esgoto_inexistente = fields.Int(allow_none=True, validate=validate.OneOf([0, 1]))


class InstituicaoEnsinoResponseSchema(Schema):

    id = fields.Int()

    no_entidade = fields.Str()

    co_entidade = fields.Int()

    no_uf = fields.Str()

    sg_uf = fields.Str()

    co_uf = fields.Int()

    no_municipio = fields.Str()

    co_municipio = fields.Int()

    no_mesorregiao = fields.Str(
        allow_none=True
    )

    co_mesorregiao = fields.Int(
        allow_none=True
    )

    no_microrregiao = fields.Str(
        allow_none=True
    )

    co_microrregiao = fields.Int(
        allow_none=True
    )

    nu_ano_censo = fields.Int()

    no_regiao = fields.Str(
        allow_none=True
    )

    co_regiao = fields.Int(
        allow_none=True
    )

    qt_mat_bas = fields.Int()

    qt_mat_inf = fields.Int()

    qt_mat_fund = fields.Int()

    qt_mat_med = fields.Int()

    qt_mat_prof = fields.Int()

    qt_mat_eja = fields.Int()

    qt_mat_esp = fields.Int()

    created_at = fields.DateTime(
        allow_none=True
    )

    deleted_at = fields.DateTime(
        allow_none=True
    )
    in_internet = fields.Int(allow_none=True)
    in_biblioteca = fields.Int(allow_none=True)
    in_laboratorio_informatica = fields.Int(allow_none=True)
    in_quadra_esportes = fields.Int(allow_none=True)
    in_acessibilidade = fields.Int(allow_none=True)
    in_agua_potavel = fields.Int(allow_none=True)
    in_esgoto_inexistente = fields.Int(allow_none=True)
