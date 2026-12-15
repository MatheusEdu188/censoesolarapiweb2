from sqlalchemy import select, func
from sqlalchemy.orm import joinedload
from helpers.database import db
from models.curso_profissional import CursoProfissional
from models.oferta_curso import OfertaCurso


class OfertaCursoRepository:
    def findAll(self, instituicao_id):
        return db.session.scalars(select(OfertaCurso)
            .join(OfertaCurso.curso).options(joinedload(OfertaCurso.curso))
            .where(OfertaCurso.instituicao_id == instituicao_id,
                   OfertaCurso.nu_ano_censo == 2025,
                   OfertaCurso.deleted_at.is_(None), CursoProfissional.deleted_at.is_(None))
            .order_by(CursoProfissional.no_curso_educ_profissional)).all()

    def findById(self, instituicao_id, curso_id, incluir_removidos=False):
        consulta = select(OfertaCurso).join(OfertaCurso.curso).where(
            OfertaCurso.instituicao_id == instituicao_id,
            OfertaCurso.curso_id == curso_id, OfertaCurso.nu_ano_censo == 2025)
        if not incluir_removidos:
            consulta = consulta.where(OfertaCurso.deleted_at.is_(None), CursoProfissional.deleted_at.is_(None))
        return db.session.scalar(consulta)

    def findCursoByCodigo(self, codigo):
        return db.session.scalar(select(CursoProfissional).where(
            CursoProfissional.co_curso_educ_profissional == codigo))

    def criarCurso(self, dados):
        curso = CursoProfissional(**dados)
        db.session.add(curso)
        db.session.flush()
        return curso

    def salvarOferta(self, instituicao_id, curso, dados):
        oferta = self.findById(instituicao_id, curso.id, incluir_removidos=True)
        if oferta is None:
            oferta = OfertaCurso(instituicao_id=instituicao_id, curso=curso, nu_ano_censo=2025)
            db.session.add(oferta)
        else:
            oferta.deleted_at = None
            from models.oferta_curso import OfertaCursoSchema
            for campo in OfertaCursoSchema().fields:
                setattr(oferta, campo, 0)
        for campo, valor in dados.items():
            setattr(oferta, campo, valor)
        db.session.commit()
        return oferta

    def update(self, oferta, dados, curso_novo=None):
        if curso_novo is not None and curso_novo.id != oferta.curso_id:
            anterior = self.findById(oferta.instituicao_id, curso_novo.id, incluir_removidos=True)
            if anterior is not None:
                # Reaproveita o vínculo removido para respeitar a chave única.
                from models.oferta_curso import OfertaCursoSchema
                for campo in OfertaCursoSchema().fields:
                    setattr(anterior, campo, getattr(oferta, campo))
                oferta.deleted_at = func.now()
                anterior.deleted_at = None
                oferta = anterior
            else:
                oferta.curso = curso_novo
        for campo, valor in dados.items():
            setattr(oferta, campo, valor)
        db.session.commit()
        return oferta

    def delete(self, oferta):
        oferta.deleted_at = func.now()
        db.session.commit()
