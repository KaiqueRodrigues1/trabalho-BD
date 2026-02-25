-- Schema: apenas Aluno, Plano e Contrata (relacionamento entre ambos)
-- Executar: psql -h localhost -U postgres -d trabalho_db -f scripts/01_schema.sql

CREATE TABLE aluno (
    id_aluno SERIAL PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    data_nascimento DATE,
    email VARCHAR(100) UNIQUE,
    status VARCHAR(50),
    bairro VARCHAR(100),
    cidade VARCHAR(100),
    cep VARCHAR(10),
    numero VARCHAR(20)
);

CREATE TABLE plano (
    id_plano SERIAL PRIMARY KEY,
    nome_plano VARCHAR(100) NOT NULL,
    descricao TEXT,
    valor DECIMAL(10, 2),
    duracao_meses INTEGER
);

CREATE TABLE contrata (
    id_contratacao SERIAL PRIMARY KEY,
    id_aluno INTEGER NOT NULL REFERENCES aluno(id_aluno) ON DELETE CASCADE,
    id_plano INTEGER NOT NULL REFERENCES plano(id_plano) ON DELETE CASCADE,
    data_inicio DATE NOT NULL,
    data_fim DATE
);
