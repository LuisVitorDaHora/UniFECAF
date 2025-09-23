CREATE DATABASE exercicio;
USE exercicio;

CREATE TABLE tbl_cursos (
	id_curso INT AUTO_INCREMENT PRIMARY KEY,
    nome_curso VARCHAR (100) NOT NULL
);

CREATE TABLE tbl_alunos (
	id_aluno INT AUTO_INCREMENT PRIMARY KEY,
    nome_aluno VARCHAR (100) NOT NULL,
    tel_aluno VARCHAR (20) NOT NULL,
    dt_nasc_aluno DATE NOT NULL,
    aluno_ativo BOOL 
);

CREATE TABLE tbl_professores (
	id_prof INT AUTO_INCREMENT PRIMARY KEY,
    nome_prof VARCHAR (100) NOT NULL,
    salario_prof DECIMAL (10,2),
    tel_prof VARCHAR (20) NOT NULL,
    FK_curso INT,
	FOREIGN KEY (FK_curso) REFERENCES tbl_cursos(id_curso)
);

CREATE TABLE tbl_materia (
	id_materia INT AUTO_INCREMENT PRIMARY KEY,
    nome_materia VARCHAR (100) NOT NULL,
    FK_curso INT,
    FOREIGN KEY (FK_curso) REFERENCES tbl_cursos(id_curso)
);

SELECT * FROM tbl_alunos;

/*DROP DATABASE unifecaf_2209;*/