from datetime import datetime
from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from helpers.database import db


class CursoProfissional(db.Model):
    __tablename__ = "tb_curso_profissional"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    co_curso_educ_profissional: Mapped[int] = mapped_column(Integer, unique=True)
    no_curso_educ_profissional: Mapped[str] = mapped_column(Text)
    id_area_curso_profissional: Mapped[int | None] = mapped_column(Integer)
    no_area_curso_profissional: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class CursoProfissionalSchema(Schema):

    co_curso_educ_profissional = fields.Int(
        required=True,
        validate=validate.Range(
            min=0
        )
    )

    no_curso_educ_profissional = fields.Str(
        required=True,
        validate=validate.Length(
            min=1,
            max=255
        )
    )

    id_area_curso_profissional = fields.Int(
        allow_none=True,
        validate=validate.Range(
            min=0
        )
    )

    no_area_curso_profissional = fields.Str(
        allow_none=True,
        validate=validate.Length(
            max=255
        )
    )


class CursoProfissionalResponseSchema(Schema):

    id = fields.Int()

    co_curso_educ_profissional = fields.Int()

    no_curso_educ_profissional = fields.Str()

    id_area_curso_profissional = fields.Int(
        allow_none=True
    )

    no_area_curso_profissional = fields.Str(
        allow_none=True
    )

    created_at = fields.DateTime(
        allow_none=True
    )

    deleted_at = fields.DateTime(
        allow_none=True
    )