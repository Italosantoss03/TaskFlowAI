"""Carrega equipe e tarefas de exemplo para a demonstração.
Uso (na raiz do projeto):  python scripts/seed_demo.py [--reset]
--reset apaga membros e tarefas existentes antes de inserir."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app import create_app
from app.demo_data import MEMBROS, TAREFAS, seed
from app.models import Member, Task, db

app = create_app()
with app.app_context():
    if "--reset" in sys.argv:
        Task.query.delete(); Member.query.delete(); db.session.commit()
    elif Member.query.count() or Task.query.count():
        sys.exit("O banco já tem dados. Use --reset para recomeçar.")
    seed(log=print)
    print(f"\n{len(MEMBROS)} membros e {len(TAREFAS)} tarefas criados. Rode: python run.py")
