from src.db.conexao import Conexao

class Tarefa:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(descricao:str, id_usuario:int, status:bool, dt_limite:str, prioridade:str) -> int:
        """Adiciona uma tarefa no banco de dados"""
        con, cur = Conexao.conectar()
        if not con:
            print('Erro ao tentar conectar')
            return None
        
        try:
            cur.execute("""
                        INSERT INTO tb_tarefas(id_usuario, descricao, status, dt_limite, prioridade)
                        values(%s, %s, %s, %s, %s)
                        """, (id_usuario, descricao, status, dt_limite, prioridade))
            id_cat = cur.lastrowid
            con.commit()
            con.close()
            return id_cat
    
        except Exception as e:
            print(f'Erro: {e}')
            return None

    @staticmethod
    def recuperar_todos(id_usuario:int) -> list[dict]:
        """Entrega toda lista de tarefas registradas do usuário"""
        con, cur = Conexao.conectar()
        if not con:
            print('Erro ao tentar conectar')
            return None

        try:
            cur.execute("""
                        SELECT descricao, dt_limite, status, prioridade, id_tarefa from tb_tarefas
                        where id_usuario = %s
                        order by dt_limite;
                        """, (id_usuario,))
            categorias = cur.fetchall()
            con.close()
            return categorias
        
        except Exception as e:
            print(f'Erro: {e}')
            return None
    
    @staticmethod
    def recuperar_por_status(id_usuario:int, status:bool) -> list[dict]:
        """Entrega a lista de tarefas registradas do usuário baseado no seus status"""
        con, cur = Conexao.conectar()
        if not con:
            print('Erro ao tentar conectar')
            return None

        try:
            cur.execute("""
                        SELECT descricao, dt_limite, status, prioridade, id_tarefa from tb_tarefas
                        where id_usuario = %s and status = %s
                        order by dt_limite;
                        """, (id_usuario, status))
            categorias = cur.fetchall()
            con.close()
            return categorias
        
        except Exception as e:
            print(f'Erro: {e}')
            return None

    @staticmethod
    def excluir(id_tarefa:int) -> bool:
        """Exclui uma tarefa do banco de dados"""
        con, cur = Conexao.conectar()
        if not con:
            print('Erro ao tentar conectar')
            return None

        try:
            cur.execute("""
                        delete from tb_tarefas
                        where id_tarefa = %s;
                        """, (id_tarefa,))
            con.commit()
            con.close()
            return True
        
        except Exception as e:
            print(f'Erro: {e}')
            return None

    @staticmethod
    def atualizar_status(status:bool, id_tarefa:int) -> bool:
        """Atualiza o status de uma tarefa no banco de dados"""
        con, cur = Conexao.conectar()
        if not con:
            print('Erro ao tentar conectar')
            return None

        try:
            cur.execute("""
                        update tb_tarefas
                        set status = %s
                        where id_tarefa = %s;
                        """, (status,id_tarefa))
            con.commit()
            con.close()
            return True
        
        except Exception as e:
            print(f'Erro: {e}')
            return None