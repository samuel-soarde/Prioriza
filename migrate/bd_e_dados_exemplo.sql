CREATE DATABASE if not exists db_Prioriza;

use db_Prioriza;

CREATE TABLE if not exists tb_usuarios (
 id_usuario INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
 login VARCHAR(40) not null unique,
 senha VARCHAR(200) not null
);


CREATE TABLE if not exists tb_tarefas (
 id_tarefa INT NOT NULL AUTO_INCREMENT,
 id_usuario INT NOT NULL,
 descricao VARCHAR(400) not null,
 status BOOL,
 dt_limite DATE,
 prioridade VARCHAR(10),

 PRIMARY KEY (id_tarefa,id_usuario),

 FOREIGN KEY (id_usuario) REFERENCES tb_usuarios (id_usuario)
);

insert into tb_usuarios(login, senha)
values('','');
insert into tb_usuarios(login, senha)
values('Rodrigo','123');
insert into tb_usuarios(login, senha)
values('Palma','123');

insert into tb_tarefas(id_usuario, descricao, status, dt_limite, prioridade)
values('1','Fazer o banco de dados','0','2026-12-08','Alta');
insert into tb_tarefas(id_usuario, descricao, status, dt_limite, prioridade)
values('2','Ir fazer as compras do mês','0','2026-12-08','Alta');
insert into tb_tarefas(id_usuario, descricao, status, dt_limite, prioridade)
values('3','Matar o mar morto','0','2026-12-08','Alta');