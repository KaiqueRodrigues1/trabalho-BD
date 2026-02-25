-- Popula apenas aluno, plano e contrata
-- Executar: psql -h localhost -U postgres -d trabalho_db -f scripts/02_seed.sql

INSERT INTO plano (nome_plano, descricao, valor, duracao_meses) VALUES
('Básico', 'Acesso à musculação e aeróbicos', 89.90, 1),
('Premium', 'Acesso completo + aulas em grupo', 149.90, 1),
('Anual Básico', 'Plano básico com desconto anual', 899.00, 12),
('Anual Premium', 'Plano premium com desconto anual', 1499.00, 12),
('Light', 'Acesso 3x por semana', 69.90, 1);

INSERT INTO aluno (nome, cpf, data_nascimento, email, status, bairro, cidade, cep, numero) VALUES
('João Silva', '111.222.333-44', '1990-05-15', 'joao@email.com', 'ativo', 'Centro', 'São Paulo', '01310-100', '100'),
('Maria Santos', '222.333.444-55', '1985-08-22', 'maria@email.com', 'ativo', 'Jardins', 'São Paulo', '01415-001', '250'),
('Pedro Oliveira', '333.444.555-66', '1995-02-10', 'pedro@email.com', 'ativo', 'Pinheiros', 'São Paulo', '05422-001', '88'),
('Ana Costa', '444.555.666-77', '1988-11-30', 'ana@email.com', 'inativo', 'Moema', 'São Paulo', '04083-001', '1200'),
('Carlos Lima', '555.666.777-88', '1992-07-05', 'carlos@email.com', 'ativo', 'Vila Madalena', 'São Paulo', '05435-000', '450');

INSERT INTO contrata (id_aluno, id_plano, data_inicio, data_fim) VALUES
(1, 2, '2024-01-15', NULL),
(2, 1, '2024-02-01', NULL),
(3, 3, '2024-01-10', '2025-01-10'),
(4, 1, '2023-06-01', '2024-05-31'),
(5, 2, '2024-03-01', NULL);
