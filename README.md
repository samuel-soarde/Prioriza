# ✅ Prioriza — Gerenciador de Tarefas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Arquitetura MVC](https://img.shields.io/badge/Arquitetura-MVC-1E293B?style=for-the-badge)

## 1. Sobre o Projeto

Este projeto foi desenvolvido como parte da minha jornada prática de aprendizado em **Desenvolvimento de Sistemas**, com o objetivo de construir uma aplicação desktop completa integrada a um banco de dados relacional.

O **Prioriza** é um gerenciador de tarefas pensado para ajudar usuários a organizar suas atividades diárias por nível de urgência e prazo. Ao desenvolvê-lo, busquei aplicar na prática a separação de responsabilidades utilizando o padrão arquitetural **MVC (Model-View-Controller)**, manipulação de estado e rotas assíncronas com **Flet**, além da modelagem e integração direta com **MySQL**.

---

## 2. O que o Projeto Faz

A aplicação oferece um fluxo completo de autenticação e gerenciamento individual de tarefas por usuário:

* **Cadastro e Autenticação (`/cadastro` e `/login`):** Criação de conta e validação de login com feedback visual imediato (`SnackBar` e alteração dinâmica de cores nos formulários) e controle de sessão do usuário logado.
* **Tela Inicial e Guia Interativo (`/home`):** Apresentação da plataforma com um tutorial passo a passo em modal (`AlertDialog`) para orientar novos usuários.
* **Gestão de Tarefas (`/tarefas`):**
  * **Cadastro de pendências:** Adição de tarefas com descrição, seletor de data limite (`DatePicker`) e classificação por prioridade (**Alta**, **Média** ou **Baixa**) com etiquetas coloridas.
  * **Filtros por status:** Visualização dinâmica de tarefas **Todas**, **À fazer** ou **Feito**.
  * **Controle de conclusão e exclusão:** Marcação de tarefas concluídas via `Checkbox` e remoção definitiva do banco de dados.
  * **Barra de Progresso Ponderada:** Cálculo automático do avanço do usuário levando em conta o peso de cada prioridade (Baixa = 1, Média = 2, Alta = 3).

---

## 3. Tecnologias e Arquitetura

* **Python 3**
* **Flet** (Framework para construção da interface gráfica e gerenciamento de rotas/views)
* **MySQL & `mysql-connector-python`** (Persistência de dados relacional)

### Estrutura e Tomada de Decisão (Padrão MVC)
Para manter o código limpo, modular e fácil de dar manutenção, estruturei o sistema separando a interface gráfica das regras de banco de dados:

```text
prioriza/
├── main.py                  # Ponto de entrada, configuração de rotas e barra de navegação
├── bd_e_dados_exemplo.sql   # Script DDL/DML para criação do banco e dados iniciais
├── DER_Prioriza.png         # Diagrama Entidade-Relacionamento
└── src/
    ├── db/
    │   └── conexao.py       # Gerenciamento da conexão com o MySQL
    ├── model/
    │   ├── m_usuario.py     # Operações SQL de cadastro e autenticação de usuários
    │   └── m_tarefa.py      # Operações CRUD e filtros de tarefas no banco
    ├── view/
    │   ├── view_login.py    # Tela de login
    │   ├── view_cadastro.py # Tela de cadastro de usuário
    │   ├── view_home.py     # Tela inicial e tutorial
    │   └── view_tarefas.py  # Painel principal de gerenciamento e progresso
    └── img/                 # Ícones, logotipo e mascotes da interface
```

### Banco de Dados (`db_Prioriza`)
O banco relacional possui duas tabelas principais conectadas por chave estrangeira (`1:N`):
* **`tb_usuarios`:** Armazena `id_usuario` (PK), `login` (único) e `senha`.
* **`tb_tarefas`:** Armazena `id_tarefa` (PK), `id_usuario` (FK), `descricao`, `status`, `dt_limite` e `prioridade`.

---

## 4. Como Executar Localmente

Siga o passo a passo abaixo para configurar o banco de dados e rodar a aplicação na sua máquina:

### Pré-requisitos
* **Python 3.10+** instalado;
* **Servidor MySQL** ativo na porta `3306`.

### Passo 1: Clonar o repositório
Abra o terminal e clone o projeto:
```bash
git clone [https://github.com/samuel-soarde/prioriza.git](https://github.com/samuel-soarde/prioriza.git)
cd prioriza
```
*(Substitua a URL acima caso o nome do seu repositório no GitHub seja diferente.)*

### Passo 2: Configurar o Banco de Dados MySQL
1. Abra o seu gerenciador MySQL (MySQL Workbench, DBeaver ou terminal).
2. Execute o script **`bd_e_dados_exemplo.sql`** disponível na raiz do projeto para criar o banco `db_Prioriza`, as tabelas `tb_usuarios` e `tb_tarefas` e inserir os registros de exemplo.
3. Caso o usuário ou senha do seu MySQL local sejam diferentes de `root` / `root`, atualize as credenciais no arquivo `src/db/conexao.py`.

### Passo 3: Criar um ambiente virtual e instalar as dependências
No terminal, dentro da pasta do projeto, execute:
```bash
python -m venv venv
```
Ative o ambiente virtual:
* **Windows:**
  ```bash
  venv\Scripts\activate
  ```
* **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```

Em seguida, instale o **Flet** e o conector do **MySQL**:
```bash
pip install flet mysql-connector-python
```

### Passo 4: Executar a aplicação
Com o ambiente virtual ativado e o MySQL rodando, inicie o sistema:
```bash
python main.py
```

---

## 5. Contato

Fique à vontade para entrar em contato comigo ou acompanhar outros projetos no meu portfólio:

* **GitHub:** [github.com/samuel-soarde](https://github.com/samuel-soarde)
* **LinkedIn:** [linkedin.com/in/seu-perfil-aqui](https://www.linkedin.com/)