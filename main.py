import os
from datetime import date
from decimal import Decimal
from typing import Generator

from fastapi import Depends, FastAPI, HTTPException, Path
from pydantic import BaseModel, ConfigDict
from sqlalchemy import Column, Date, ForeignKey, Integer, Numeric, String, Text, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/trabalho_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Models
class Aluno(Base):
    __tablename__ = "aluno"
    id_aluno = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(200), nullable=False)
    cpf = Column(String(14), nullable=False, unique=True)
    data_nascimento = Column(Date)
    email = Column(String(100), unique=True)
    status = Column(String(50))
    bairro = Column(String(100))
    cidade = Column(String(100))
    cep = Column(String(10))
    numero = Column(String(20))


class Plano(Base):
    __tablename__ = "plano"
    id_plano = Column(Integer, primary_key=True, autoincrement=True)
    nome_plano = Column(String(100), nullable=False)
    descricao = Column(Text)
    valor = Column(Numeric(10, 2))
    duracao_meses = Column(Integer)


class Contrata(Base):
    __tablename__ = "contrata"
    id_contratacao = Column(Integer, primary_key=True, autoincrement=True)
    id_aluno = Column(Integer, ForeignKey("aluno.id_aluno", ondelete="CASCADE"), nullable=False)
    id_plano = Column(Integer, ForeignKey("plano.id_plano", ondelete="CASCADE"), nullable=False)
    data_inicio = Column(Date, nullable=False)
    data_fim = Column(Date)


# Schemas
class AlunoSchema(BaseModel):
    nome: str
    cpf: str
    data_nascimento: date | None = None
    email: str | None = None
    status: str | None = None
    bairro: str | None = None
    cidade: str | None = None
    cep: str | None = None
    numero: str | None = None


class AlunoFull(AlunoSchema):
    id_aluno: int
    model_config = ConfigDict(from_attributes=True)


class PlanoSchema(BaseModel):
    nome_plano: str
    descricao: str | None = None
    valor: Decimal | None = None
    duracao_meses: int | None = None


class PlanoFull(PlanoSchema):
    id_plano: int
    model_config = ConfigDict(from_attributes=True)


class ContrataSchema(BaseModel):
    id_aluno: int
    id_plano: int
    data_inicio: date
    data_fim: date | None = None


class ContrataFull(ContrataSchema):
    id_contratacao: int
    model_config = ConfigDict(from_attributes=True)


class AlunoUpdate(BaseModel):
    nome: str | None = None
    cpf: str | None = None
    data_nascimento: date | None = None
    email: str | None = None
    status: str | None = None
    bairro: str | None = None
    cidade: str | None = None
    cep: str | None = None
    numero: str | None = None


class PlanoUpdate(BaseModel):
    nome_plano: str | None = None
    descricao: str | None = None
    valor: Decimal | None = None
    duracao_meses: int | None = None


class ContrataUpdate(BaseModel):
    id_aluno: int | None = None
    id_plano: int | None = None
    data_inicio: date | None = None
    data_fim: date | None = None


# CRUD helper
def crud(Model, Schema, UpdateSchema, FullSchema, pk: str):
    def listar(db: Session = Depends(get_db)):
        return db.query(Model).all()

    def obter(id: int = Path(..., example=1), db: Session = Depends(get_db)):
        r = db.query(Model).filter(getattr(Model, pk) == id).first()
        if not r:
            raise HTTPException(404, f"Não encontrado")
        return r

    def criar(obj: Schema, db: Session = Depends(get_db)):
        r = Model(**obj.model_dump())
        db.add(r)
        db.commit()
        db.refresh(r)
        return r

    def atualizar(id: int = Path(..., example=1), obj: UpdateSchema = ..., db: Session = Depends(get_db)):
        r = db.query(Model).filter(getattr(Model, pk) == id).first()
        if not r:
            raise HTTPException(404, f"Não encontrado")
        for k, v in obj.model_dump(exclude_unset=True).items():
            setattr(r, k, v)
        db.commit()
        db.refresh(r)
        return r

    def deletar(id: int = Path(..., example=1), db: Session = Depends(get_db)):
        r = db.query(Model).filter(getattr(Model, pk) == id).first()
        if not r:
            raise HTTPException(404, f"Não encontrado")
        db.delete(r)
        db.commit()
        return {"ok": True}

    return listar, obter, criar, atualizar, deletar


# App
Base.metadata.create_all(engine)
app = FastAPI(title="Academia CRUD")

# Aluno
la, oa, ca, aa, da = crud(Aluno, AlunoSchema, AlunoUpdate, AlunoFull, "id_aluno")
app.get("/alunos", response_model=list[AlunoFull])(la)
app.get("/alunos/{id}", response_model=AlunoFull)(oa)
app.post("/alunos", response_model=AlunoFull)(ca)
app.put("/alunos/{id}", response_model=AlunoFull)(aa)
app.delete("/alunos/{id}")(da)

# Plano
lp, op, cp, ap, dp = crud(Plano, PlanoSchema, PlanoUpdate, PlanoFull, "id_plano")
app.get("/planos", response_model=list[PlanoFull])(lp)
app.get("/planos/{id}", response_model=PlanoFull)(op)
app.post("/planos", response_model=PlanoFull)(cp)
app.put("/planos/{id}", response_model=PlanoFull)(ap)
app.delete("/planos/{id}")(dp)

# Contrata
lc, oc, cc, ac, dc = crud(Contrata, ContrataSchema, ContrataUpdate, ContrataFull, "id_contratacao")
app.get("/contrata", response_model=list[ContrataFull])(lc)
app.get("/contrata/{id}", response_model=ContrataFull)(oc)
app.post("/contrata", response_model=ContrataFull)(cc)
app.put("/contrata/{id}", response_model=ContrataFull)(ac)
app.delete("/contrata/{id}")(dc)


@app.get("/")
def root():
    return {"docs": "/docs"}
