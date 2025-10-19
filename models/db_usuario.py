import sqlite3
from os import path
from .usuario import Usuario

class UsuarioNaoEncontrado(Exception):
    pass

class DB:
    """Classe responsável por criar o database e as tabelas"""

    def __init__(self, db_path):
        self._db_path = None
        self.set_db_path(db_path)            


    def get_db_path(self):
        return self._db_path
    
    @staticmethod
    def check_db_existe(db_path):
        return path.isfile(db_path)
    
    def set_db_path(self, db_path):
        self._db_path = db_path
        # if not DB.check_db_existe(db_path):
        #     self._db_path = db_path
        # else:
        #     raise ValueError(f'Arquivo {db_path} já existe')
    
    def init_db(self):
        try:
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tb_usuario(
                    user_id INTEGER PRIMARY KEY,
                    nome_completo TEXT NOT NULL,
                    dt_nascimento TEXT NOT NULL,
                    desc_email TEXT UNIQUE,
                    desc_celular TEXT UNIQUE
                )
            """)
            db_con.commit()
        except Exception as e:
            raise Exception(str(e))
        finally:
            db_con.close()

    def drop_table_usuario(self):
        """"
            Deleta a table tb_usuario se ela existir.
            funcao exclusiva para uso nos testes
        """
        try:
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()
            cursor.execute("""
                CREATE TABLE IF EXISTS tb_usuario;
            """)
            db_con.commit()
        except Exception as e:
            raise Exception(str(e))
        finally:
            db_con.close()

    def add_usuario(self, usuario):
        try:
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()
            cursor.execute(
                """INSERT INTO tb_usuario(nome_completo, dt_nascimento, desc_email, desc_celular)
                VALUES (?, ?, ?, ?)""",
                (
                    usuario.get_nome_completo(),
                    usuario.get_dt_nascimento(),
                    usuario.get_email(),
                    usuario.get_celular()
                )
            )
            db_con.commit()
            print("Usuario criado")

        except sqlite3.IntegrityError as e:
            raise sqlite3.IntegrityError(str(e))
        
        except Exception as e:
            raise Exception(str(e))
        
        finally:
            db_con.close()

    def get_usuarios(self):
        try:
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()
            cursor.execute("SELECT * FROM tb_usuario")
            usuarios = cursor.fetchall()
            return usuarios
        
        except UsuarioNaoEncontrado:
            raise UsuarioNaoEncontrado("Nenhum registro encontrado")
        
        except Exception as e:
            raise Exception(str(e))
        
        finally:
            db_con.close()

    def get_usuario(self, user_id):
        try:
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()
            cursor.execute(
                "SELECT * FROM tb_usuario WHERE user_id = ?",
                (user_id,)
            )
            usuario = cursor.fetchone()

            # se o usuario existe
            if not usuario:
               raise UsuarioNaoEncontrado("Usuário não encontrado")
            return usuario
        except UsuarioNaoEncontrado:
            raise UsuarioNaoEncontrado("Usuário não encontrado")
        finally:
            db_con.close()

    def update_usuario(self,user_id, usuario):
        try:
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()

            cursor.execute(
                """
                    UPDATE tb_usuario
                    SET
                        nome_completo = ?,
                        dt_nascimento = ?,
                        desc_email = ?,
                        desc_celular = ?
                    WHERE
                        user_id = ?
                """,
                (
                    usuario.get_nome_completo(),
                    usuario.get_dt_nascimento(),
                    usuario.get_email(),
                    usuario.get_celular(),
                    user_id
                )
            )
            db_con.commit()
            print("Usuario atualizado!")
        except sqlite3.IntegrityError as e:
            raise sqlite3.IntegrityError(str(e))
        

        except Exception as e:
            raise Exception(str(e))
        
        finally:
            db_con.close()

    def delete_usuario(self,user_id):
        try:
        
            db_con = sqlite3.connect(self.get_db_path())
            cursor = db_con.cursor()

            cursor.execute(
                """
                    DELETE FROM tb_usuario
                    WHERE
                        user_id = ?
                """,
                (user_id,)
            )
            db_con.commit()
        except Exception as e:
            print(e)
        finally:
            db_con.close()