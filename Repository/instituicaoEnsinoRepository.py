from psycopg2.extras import RealDictCursor

from helpers.database import get_db_connection


class InstituicaoEnsinoRepository:
    def listar_cursos(
        self,
        id_instituicao: int,
        ano_censo: int,
    ) -> list[dict] | None:
        connection = get_db_connection()
        try:
            with connection:
                with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                    cursor.execute(
                        """
                        SELECT 1
                        FROM tb_instituicao_ensino
                        WHERE id = %s
                          AND nu_ano_censo = %s
                          AND deleted_at IS NULL
                        """,
                        (id_instituicao, ano_censo),
                    )
                    if cursor.fetchone() is None:
                        return None

                    cursor.execute(
                        """
                        SELECT
                            curso.id AS curso_id,
                            curso.co_curso_educ_profissional,
                            curso.no_curso_educ_profissional,
                            curso.id_area_curso_profissional,
                            curso.no_area_curso_profissional,
                            oferta.nu_ano_censo,
                            oferta.qt_curso_tec,
                            oferta.qt_mat_curso_tec,
                            oferta.qt_curso_tec_iftp,
                            oferta.qt_mat_curso_tec_iftp,
                            oferta.qt_curso_tec_iftp_mt,
                            oferta.qt_mat_curso_tec_iftp_mt,
                            oferta.qt_curso_tec_iftp_otme,
                            oferta.qt_mat_curso_tec_iftp_otme,
                            oferta.qt_curso_tec_iftp_oe,
                            oferta.qt_mat_curso_tec_iftp_oe,
                            oferta.qt_curso_tec_nm,
                            oferta.qt_mat_curso_tec_nm,
                            oferta.qt_curso_tec_conc,
                            oferta.qt_mat_curso_tec_conc,
                            oferta.qt_curso_tec_subs,
                            oferta.qt_mat_curso_tec_subs,
                            oferta.qt_curso_tec_iftp_ct,
                            oferta.qt_mat_curso_tec_iftp_ct,
                            oferta.qt_curso_tec_eja,
                            oferta.qt_mat_curso_tec_eja
                        FROM tb_oferta_curso AS oferta
                        JOIN tb_curso_profissional AS curso
                          ON curso.id = oferta.curso_id
                        WHERE oferta.instituicao_id = %s
                          AND oferta.nu_ano_censo = %s
                          AND oferta.deleted_at IS NULL
                          AND curso.deleted_at IS NULL
                        ORDER BY curso.no_curso_educ_profissional
                        """,
                        (id_instituicao, ano_censo),
                    )
                    return [dict(row) for row in cursor.fetchall()]
        finally:
            connection.close()
