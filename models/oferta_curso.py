from datetime import datetime
from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, DateTime, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from helpers.database import db
from models.curso_profissional import CursoProfissional, CursoProfissionalResponseSchema
from models.instituicao_ensino import InstituicaoEnsino


class OfertaCurso(db.Model):
    __tablename__ = "tb_oferta_curso"
    __table_args__ = (UniqueConstraint("instituicao_id", "curso_id", "nu_ano_censo"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    instituicao_id: Mapped[int] = mapped_column(ForeignKey("tb_instituicao_ensino.id", ondelete="RESTRICT"))
    curso_id: Mapped[int] = mapped_column(ForeignKey("tb_curso_profissional.id", ondelete="RESTRICT"))
    nu_ano_censo: Mapped[int] = mapped_column(Integer)
    qt_curso_tec: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_iftp: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_iftp: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_iftp_mt: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_iftp_mt: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_iftp_otme: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_iftp_otme: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_iftp_oe: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_iftp_oe: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_nm: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_nm: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_conc: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_conc: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_subs: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_subs: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_iftp_ct: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_iftp_ct: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_curso_tec_eja: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    qt_mat_curso_tec_eja: Mapped[int | None] = mapped_column(Integer().evaluates_none(), server_default="0")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)
    curso: Mapped[CursoProfissional] = relationship()
    instituicao: Mapped[InstituicaoEnsino] = relationship()


class OfertaCursoSchema(Schema):
    qt_curso_tec = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_iftp = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_iftp_mt = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_mt = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_iftp_otme = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_otme = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_iftp_oe = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_oe = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_nm = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_nm = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_conc = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_conc = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_subs = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_subs = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_iftp_ct = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_ct = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_curso_tec_eja = fields.Int(allow_none=True, validate=validate.Range(min=0))
    qt_mat_curso_tec_eja = fields.Int(allow_none=True, validate=validate.Range(min=0))


class CadastroOfertaSchema(OfertaCursoSchema):
    co_curso_educ_profissional = fields.Int(required=True, validate=validate.Range(min=1))
    no_curso_educ_profissional = fields.Str(validate=validate.Length(min=1, max=255))
    id_area_curso_profissional = fields.Int(allow_none=True, validate=validate.Range(min=0))
    no_area_curso_profissional = fields.Str(allow_none=True, validate=validate.Length(max=255))


class OfertaCursoResponseSchema(OfertaCursoSchema):
    id = fields.Int(attribute="curso_id")
    oferta_id = fields.Int(attribute="id")
    instituicao_id = fields.Int()
    nu_ano_censo = fields.Int()
    co_curso_educ_profissional = fields.Int(attribute="curso.co_curso_educ_profissional")
    no_curso_educ_profissional = fields.Str(attribute="curso.no_curso_educ_profissional")
    id_area_curso_profissional = fields.Int(attribute="curso.id_area_curso_profissional", allow_none=True)
    no_area_curso_profissional = fields.Str(attribute="curso.no_area_curso_profissional", allow_none=True)
    created_at = fields.DateTime(attribute="curso.created_at")
    deleted_at = fields.DateTime(attribute="curso.deleted_at", allow_none=True)
