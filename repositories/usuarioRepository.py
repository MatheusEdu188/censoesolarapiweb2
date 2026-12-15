
from helpers.database import get_db_connection
from models.usuario import Usuario

class UsuarioRepository:

    def findAll(self):
        conn = get_db_connection()

        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, nome, email, cpf, nascimento
                FROM tb_usuario
                WHERE deleted_at IS NULL
                ORDER BY id
            """)

            return [
                Usuario.from_tuple(row)
                for row in cursor.fetchall()
            ]

    def findById(self, id):
        conn = get_db_connection()

        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, nome, email, cpf, nascimento
                FROM tb_usuario
                WHERE id = %s AND deleted_at IS NULL
            """, (id,))

            row = cursor.fetchone()

            return Usuario.from_tuple(row) if row else None

    def insert(self, usuario: Usuario):
        conn = get_db_connection()

        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO tb_usuario (
                    nome, email, cpf, nascimento
                )
                VALUES (%s, %s, %s, %s)
                RETURNING id, nome, email, cpf, nascimento
            """, (
                usuario.nome,
                usuario.email,
                usuario.cpf,
                usuario.nascimento
            ))

            row = cursor.fetchone()

        conn.commit()

        return Usuario.from_tuple(row) if row else None

    def update(self, usuario: Usuario):
        conn = get_db_connection()

        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE tb_usuario
                SET nome=%s, email=%s, cpf=%s, nascimento=%s
                WHERE id=%s AND deleted_at IS NULL
                RETURNING id, nome, email, cpf, nascimento
            """, (
                usuario.nome,
                usuario.email,
                usuario.cpf,
                usuario.nascimento,
                usuario.id
            ))

            row = cursor.fetchone()

        conn.commit()

        return Usuario.from_tuple(row) if row else None

    def delete(self, id):
        conn = get_db_connection()

        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE tb_usuario
                SET deleted_at = CURRENT_TIMESTAMP
                WHERE id = %s AND deleted_at IS NULL
                RETURNING id
            """, (id,))

            deleted = cursor.fetchone() is not None

        conn.commit()

        return deleted
