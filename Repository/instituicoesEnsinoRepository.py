from helpers.database import get_db_connection
from Model.instituicaoEnsino import InstituicaoEnsino


class InstituicoesEnsinoRepository:
    def findAll(self, limit=None, offset=0):
        conn = get_db_connection()
        sql = "SELECT * FROM tb_instituicao_ensino ORDER BY id"
        params = ()

        if limit is not None:
            sql += " LIMIT %s OFFSET %s"
            params = (limit, offset)

        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            return [InstituicaoEnsino.from_tuple(row) for row in cursor.fetchall()]

    def findByid(self, id):
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM tb_instituicao_ensino WHERE id = %s",
                (id,),
            )
            row = cursor.fetchone()

        return InstituicaoEnsino.from_tuple(row) if row is not None else None

    def insert(self, instituicao: InstituicaoEnsino):
        conn = get_db_connection()
        sql = """
            INSERT INTO tb_instituicao_ensino (
                no_entidade, co_entidade, no_uf, sg_uf, co_uf,
                no_municipio, co_municipio, no_mesorregiao, co_mesorregiao,
                no_microrregiao, co_microrregiao, nu_ano_censo, no_regiao, co_regiao,
                qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med, qt_mat_prof,
                qt_mat_eja, qt_mat_esp
            ) VALUES (
                %(no_entidade)s, %(co_entidade)s, %(no_uf)s, %(sg_uf)s, %(co_uf)s,
                %(no_municipio)s, %(co_municipio)s, %(no_mesorregiao)s, %(co_mesorregiao)s,
                %(no_microrregiao)s, %(co_microrregiao)s, %(nu_ano_censo)s, %(no_regiao)s, %(co_regiao)s,
                %(qt_mat_bas)s, %(qt_mat_inf)s, %(qt_mat_fund)s, %(qt_mat_med)s, %(qt_mat_prof)s,
                %(qt_mat_eja)s, %(qt_mat_esp)s
            )
            RETURNING *
        """

        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, instituicao.to_dict())
                row = cursor.fetchone()
            conn.commit()
            return InstituicaoEnsino.from_tuple(row)
        except Exception:
            conn.rollback()
            raise

    def update(self, instituicao: InstituicaoEnsino):
        conn = get_db_connection()
        sql = """
            UPDATE tb_instituicao_ensino
            SET
                no_entidade = %(no_entidade)s,
                co_entidade = %(co_entidade)s,
                no_uf = %(no_uf)s,
                sg_uf = %(sg_uf)s,
                co_uf = %(co_uf)s,
                no_municipio = %(no_municipio)s,
                co_municipio = %(co_municipio)s,
                no_mesorregiao = %(no_mesorregiao)s,
                co_mesorregiao = %(co_mesorregiao)s,
                no_microrregiao = %(no_microrregiao)s,
                co_microrregiao = %(co_microrregiao)s,
                nu_ano_censo = %(nu_ano_censo)s,
                no_regiao = %(no_regiao)s,
                co_regiao = %(co_regiao)s,
                qt_mat_bas = %(qt_mat_bas)s,
                qt_mat_inf = %(qt_mat_inf)s,
                qt_mat_fund = %(qt_mat_fund)s,
                qt_mat_med = %(qt_mat_med)s,
                qt_mat_prof = %(qt_mat_prof)s,
                qt_mat_eja = %(qt_mat_eja)s,
                qt_mat_esp = %(qt_mat_esp)s
            WHERE id = %(id)s
            RETURNING *
        """

        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, instituicao.to_dict())
                row = cursor.fetchone()
            conn.commit()
            return InstituicaoEnsino.from_tuple(row) if row is not None else None
        except Exception:
            conn.rollback()
            raise

    def delete(self, id: int):
        conn = get_db_connection()

        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM tb_instituicao_ensino WHERE id = %s RETURNING *",
                    (id,),
                )
                row = cursor.fetchone()
            conn.commit()
            return InstituicaoEnsino.from_tuple(row) if row is not None else None
        except Exception:
            conn.rollback()
            raise