from sqlalchemy import select, func
from helpers.database import db
from models.instituicaoEnsino import InstituicaoEnsino


class InstituicaoEnsinoRepository:
    def findAll(self, page=1, per_page=10):
        return db.session.scalars(select(InstituicaoEnsino)
            .where(InstituicaoEnsino.deleted_at.is_(None))
            .order_by(InstituicaoEnsino.id)
            .offset((page - 1) * per_page).limit(per_page)).all()

    def findById(self, id):
        return db.session.scalar(select(InstituicaoEnsino).where(
            InstituicaoEnsino.id == id, InstituicaoEnsino.deleted_at.is_(None)))

    def insert(self, dados):
        item = InstituicaoEnsino(**dados)
        db.session.add(item)
        db.session.commit()
        return item

    def update(self, id, dados):
        item = self.findById(id)
        if item is None:
            return None
        for campo, valor in dados.items():
            setattr(item, campo, valor)
        db.session.commit()
        return item

    def delete(self, id):
        item = self.findById(id)
        if item is None:
            return False
        item.deleted_at = func.now()
        db.session.commit()
        return True

    def indicadores(self, co_uf):
        i = InstituicaoEnsino
        consulta = select(
            func.count(i.id).label("qt_instituicao_ensino"),
            func.count(i.id).filter(i.in_internet == 1).label("qt_internet"),
            func.count(i.id).filter(i.in_biblioteca == 1).label("qt_biblioteca"),
            func.count(i.id).filter(i.in_laboratorio_informatica == 1).label("qt_lab_informatica"),
            func.count(i.id).filter(i.in_quadra_esportes == 1).label("qt_quadra"),
            func.count(i.id).filter(i.in_acessibilidade == 1).label("qt_acessibilidade"),
            func.count(i.id).filter(i.in_agua_potavel == 1).label("qt_agua_potavel"),
            func.count(i.id).filter(i.in_esgoto_inexistente == 0).label("qt_esgoto"),
        ).where(i.co_uf == co_uf, i.nu_ano_censo == 2025, i.deleted_at.is_(None))
        return dict(db.session.execute(consulta).mappings().one())

    def resumoMunicipio(self, co_municipio):
        i = InstituicaoEnsino
        consulta = select(
            func.count(i.id).label("qt_instituicao_ensino"),
            func.coalesce(func.sum(i.qt_mat_bas), 0).label("qt_matricula"),
        ).where(i.co_municipio == co_municipio, i.nu_ano_censo == 2025, i.deleted_at.is_(None))
        return dict(db.session.execute(consulta).mappings().one())


#TODO escrever DML destes 2 metodos de indicadores, e explicar coalesce