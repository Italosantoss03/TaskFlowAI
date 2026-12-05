# TaskFlow AI

Gerenciador de tarefas para equipes de desenvolvimento, com **IA** (classificação automática de prioridade e categoria) e **computação quântica simulada** (distribuição de tarefas entre membros via algoritmo QAOA).

Projeto da disciplina **Fábrica de Software** integrada a **Tópicos Avançados**.

## Equipe
- Italo Waldecy Pereira dos Santos — 01711819
- Hugo Duarte Dias — 01635828
- Caio Gomes Ferrão D'ávila — 01600639
- Helio Gomes Cunha — 01599651
- Caetano Mesquita — 01619888

## Funcionalidades
- CRUD de tarefas e membros (API REST + interface web)
- **IA:** TF-IDF + Regressão Logística sugere prioridade, categoria e horas a partir do texto da tarefa
- **Quântico:** QAOA (simulador de vetor de estado em NumPy) distribui as tarefas pendentes balanceando a carga de horas
- Banco SQLite, testes automatizados (pytest), Docker

## Instalação e execução
### Local (Python 3.10+)
```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python run.py                   # http://localhost:5000
```
### Docker
```bash
docker compose up --build       # http://localhost:5000
```
### Dados de exemplo (demonstração)
```bash
python scripts/seed_demo.py --reset   # 5 membros + 12 tarefas classificadas pela IA
```
### Testes
```bash
python -m pytest -q
```

## API
| Método | Rota | Descrição |
|---|---|---|
| GET/POST | `/api/tasks` | lista / cria tarefa (IA preenche campos vazios) |
| PUT/DELETE | `/api/tasks/<id>` | atualiza / remove |
| GET/POST | `/api/members` | lista / cria membro |
| DELETE | `/api/members/<id>` | remove membro |
| POST | `/api/classify` | `{"text": "..."}` → prioridade, categoria, horas |
| GET | `/api/ai/metrics` | acurácia em validação cruzada |
| POST | `/api/optimize` | distribui tarefas com QAOA |

## Estrutura
```
app/ai/        classificador e dataset
app/quantum/   simulador QAOA
app/           modelos, rotas, templates e static
tests/         testes (api, ia, quântico)
docs/          documentação final
```
Documentação completa em [docs/](docs/).
