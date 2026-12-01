from typing import Optional
from pydantic import BaseModel
from sqlmodel import SQLModel, Field
from datetime import date


#classes - Banco conexão

class TarefaCriar(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    data_limite: Optional[date] = None

class TarefaAtualizar(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    concluida: bool = False
    prioridade: int = 1
    data_limite: Optional[date] = None


class Tarefa(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    descricao: Optional[str] = None
    concluida: bool = False
    prioridade: int = 1
    data_limite: Optional[date] = None