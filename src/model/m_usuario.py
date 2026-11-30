from src.db.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(login:str, senha:str) -> bool:
        """Insere os dados do usuário no banco de dados. True = cadastro efetuado. False = ocorreu um erro no cadastro."""
        con, cur = Conexao.conectar()

        if not con:
            print('Erro ao tentar conectar')
            return False

        try:
            cur.execute("""
                        INSERT INTO tb_usuarios (login, senha)
                        values(%s, %s);
                        """, (login, senha))
            con.commit()
            con.close()
            return True

        except Exception as e:
            print(f'ERRO AO INSERIR: {e}')
            return False

    @staticmethod
    def verificar(login:str, senha:str) -> dict:
        """Verifica se o login e senha passados via parâmetro existem no banco de dados. 
        Se o usuário existir, o dicionário traz todas as informações do usuário cadastrado. 
        Se o usuário não existir, será retornado um dicionário vazio."""

        con, cur = Conexao.conectar()
        if not con:
            print('Erro ao tentar conectar')
            return None

        try:
            cur.execute("""
                        select id_usuario, login from tb_usuarios
                        where binary login = %s 
                        and binary senha = %s;
                        """, (login, senha))
            resultado_select = cur.fetchone()
            con.close()
            return resultado_select

        except Exception as e:
            print(f'Usuário ou senha errado: {e}')
            return None