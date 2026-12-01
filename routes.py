from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select
from datetime import date
from database import engine
from models import Tarefa, TarefaCriar, TarefaAtualizar


router = APIRouter()

# Rotas para Api

@router.post("/tarefas", response_model=Tarefa, status_code=201)
def criar_tarefa(dados: TarefaCriar):
    tarefa = Tarefa(
        titulo=dados.titulo,
        descricao=dados.descricao,
        data_limite=dados.data_limite,
    )
    with Session(engine) as session:
        session.add(tarefa)
        session.commit()
        session.refresh(tarefa)
        return tarefa
    
@router.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas():
    with Session(engine) as session:
        return session.exec(select(Tarefa)).all()

# Inovação: Lista as tarefas pendentes onde o prazo já passou
@router.get("/tarefas/atrasadas", response_model=list[Tarefa])
def listar_atrasadas():
    with Session(engine) as session:
        consulta = select(Tarefa).where(
            Tarefa.concluida == False,
            Tarefa.data_limite < date.today(),
        )
        return session.exec(consulta).all()


# Inovação: Sugere a próxima tarefa a fazer: a pendente com o prazo mais próximo
@router.get("/tarefas/proxima", response_model=Tarefa)
def proxima_tarefa():
    with Session(engine) as session:
        consulta = (
            select(Tarefa)
            .where(Tarefa.concluida == False)
            .order_by(
                Tarefa.data_limite.is_(None),  # tarefas sem prazo ficam por último
                Tarefa.data_limite,            # prazo mais próximo primeiro
                Tarefa.prioridade.desc(),      # em caso de empate, a mais prioritária
            )
        )
        tarefa = session.exec(consulta).first()
        if not tarefa:
            raise HTTPException(status_code=404, detail="Nenhuma tarefa pendente")
        return tarefa

@router.get ("/tarefas/{tarefa_id}", response_model=Tarefa)
def buscar_tarefa(tarefa_id: int):
    with Session(engine) as session: 
        tarefa = session.get(Tarefa, tarefa_id)
        if not tarefa:
            raise HTTPException(status_code=404, detail="Tarefa não encontrada")
        return tarefa

@router.put("/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, dados: TarefaAtualizar):
    with Session(engine) as session:
        tarefa = session.get(Tarefa, tarefa_id)
        if not tarefa:
            raise HTTPException(status_code=404, detail="Tarefa não encontrada")
        tarefa.titulo = dados.titulo
        tarefa.descricao = dados.descricao
        tarefa.concluida = dados.concluida
        tarefa.prioridade = dados.prioridade
        tarefa.data_limite = dados.data_limite
        session.add(tarefa)
        session.commit()
        session.refresh(tarefa)
        return tarefa

@router.delete("/tarefas/{tarefa_id}", status_code=204)
def apagar_tarefa(tarefa_id: int):
    with Session(engine) as session:
        tarefa = session.get(Tarefa, tarefa_id)
        if not tarefa:
            raise HTTPException(status_code=404, detail="Tarefa não encontrada")
        session.delete(tarefa)
        session.commit()