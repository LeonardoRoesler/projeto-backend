# Projeto Back-End

API REST de lista de tarefas, feita com FastAPI e SQLModel, usando SQLite como banco de dados.

## O que a API faz

Dá para criar, listar, buscar, atualizar e apagar tarefas. Cada tarefa tem título, descrição, prioridade, se já foi concluída e se quiser, uma data limite.

Como inovação, a API mostra quais tarefas estão atrasadas e sugere qual tarefa fazer primeiro, olhando o prazo e a prioridade.

## Rodando localmente

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/LeonardoRoesler/projeto-backend.git
cd projeto-backend
```

Crie e ative o ambiente virtual:

```bash
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# Windows (Prompt de Comando)
.venv\Scripts\activate.bat

# Linux / macOS
source .venv/bin/activate
```

Instale as dependências e suba o servidor:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

A API fica disponível em `http://127.0.0.1:8000` e a documentação interativa em `http://127.0.0.1:8000/docs`.

O banco de dados (`tarefas.db`) é criado automaticamente na primeira execução.

## Rotas

- `POST /tarefas` cria uma tarefa;
- `GET /tarefas` lista todas as tarefas;
- `GET /tarefas/atrasadas` lista as que passaram do prazo;
- `GET /tarefas/proxima` mostra qual fazer primeiro;
- `GET /tarefas/{id}` busca uma tarefa;
- `PUT /tarefas/{id}` atualiza uma tarefa;
- `DELETE /tarefas/{id}` apaga uma tarefa.

## Testes

Para rodar os testes: `pytest -v`
Os testes cobrem 99% do código.
