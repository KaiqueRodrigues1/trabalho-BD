# Sistema de Academia - CRUD

API REST com FastAPI que realiza operações CRUD nas tabelas **Aluno**, **Plano** e **Contrata** (relacionamento Aluno × Plano), persistindo os dados em PostgreSQL.

---

## Pré-requisitos

- **Python 3.11+**
- **Docker** e **Docker Compose** (para subir o banco PostgreSQL)

---

## 1. Ambiente virtual

Crie e ative um ambiente virtual para isolar as dependências do projeto:

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows
```

---

## 2. Dependências

Instale as bibliotecas Python usadas pela API:

```bash
pip install -r requirements.txt
```

Principais pacotes: FastAPI, Uvicorn, SQLAlchemy, psycopg2 (driver PostgreSQL).

---

## 3. Docker Compose

O banco de dados PostgreSQL é executado em um container Docker. O `docker-compose.yml` define:

- **Imagem:** `postgres:16-alpine` (PostgreSQL 16, leve)
- **Container:** `trabalho_db_postgres`
- **Variáveis de ambiente:**
  - `POSTGRES_USER`: usuário do banco
  - `POSTGRES_PASSWORD`: senha
  - `POSTGRES_DB`: nome do banco
- **Porta:** 5432 exposta no host
- **Volume:** `postgres_data` para persistir os dados entre reinícios

Para subir o PostgreSQL em segundo plano:

```bash
docker compose up -d
```

O banco estará disponível em `localhost:5432` com usuário `postgres`, senha `postgres` e database `trabalho_db`.

---

## 4. Schema e dados iniciais

Crie as tabelas e popule com dados de exemplo:

```bash
psql -h localhost -U postgres -d trabalho_db -f scripts/01_schema.sql
psql -h localhost -U postgres -d trabalho_db -f scripts/02_seed.sql
```

---

## 5. Executar a API

```bash
uvicorn main:app --reload
```

Acesse a documentação interativa em: http://127.0.0.1:8000/docs

---

## Endpoints

| Tabela   | Listar | Obter 1 | Criar | Atualizar | Deletar     |
|----------|--------|---------|-------|-----------|-------------|
| Aluno    | `GET /alunos` | `GET /alunos/{id}` | `POST /alunos` | `PUT /alunos/{id}` | `DELETE /alunos/{id}` |
| Plano    | `GET /planos` | `GET /planos/{id}` | `POST /planos` | `PUT /planos/{id}` | `DELETE /planos/{id}` |
| Contrata | `GET /contrata` | `GET /contrata/{id}` | `POST /contrata` | `PUT /contrata/{id}` | `DELETE /contrata/{id}` |
