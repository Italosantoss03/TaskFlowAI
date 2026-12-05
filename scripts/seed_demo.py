"""Carrega equipe e tarefas de exemplo para a demonstração.
Uso (na raiz do projeto):  python scripts/seed_demo.py [--reset]
--reset apaga membros e tarefas existentes antes de inserir."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app import create_app
from app.ai.classifier import get_classifier
from app.models import Member, Task, db

MEMBROS = ["Italo", "Hugo", "Caio", "Helio", "Caetano"]
# (título, horas) — prioridade e categoria ficam por conta da IA
TAREFAS = [
    ("Servidor caiu e clientes sem acesso, urgente", 3),
    ("Criar endpoint da API para relatórios em json", 8),
    ("Criar tela de login responsiva", 5),
    ("Modelar tabelas do banco de dados", 6),
    ("Configurar docker compose do projeto", 4),
    ("Escrever manual do usuário do sistema", 3),
    ("Corrigir bug grave que impede o login dos usuários", 7),
    ("Otimizar consulta sql lenta com índice", 2),
    ("Implementar gráfico no dashboard", 6),
    ("Documentar a arquitetura do projeto", 4),
    ("Corrigir erro de digitação no rodapé", 1),
    ("Configurar pipeline de deploy no github actions", 5),
]

app = create_app()
with app.app_context():
    if "--reset" in sys.argv:
        Task.query.delete(); Member.query.delete(); db.session.commit()
    elif Member.query.count() or Task.query.count():
        sys.exit("O banco já tem dados. Use --reset para recomeçar.")
    for n in MEMBROS:
        db.session.add(Member(name=n))
    clf = get_classifier()
    for titulo, horas in TAREFAS:
        p = clf.predict(titulo)
        db.session.add(Task(title=titulo, hours=horas, priority=p["priority"], category=p["category"]))
        print(f"{titulo:55} -> {p['priority']:5} {p['category']}")
    db.session.commit()
    print(f"\n{len(MEMBROS)} membros e {len(TAREFAS)} tarefas criados. Rode: python run.py")
