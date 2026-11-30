import mysql.connector

class Conexao:
    def __init__(self):
        pass

    @staticmethod
    def conectar():
        try:
            con = mysql.connector.connect(
                                        host="localhost",
                                        port="3306",
                                        user="root",
                                        password="root",
                                        database='db_Prioriza'
                                        )
            cur = con.cursor(dictionary=True)
            return con, cur

        except Exception as e:
            print(f'ERRO: {e}')
            return None, None