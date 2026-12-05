"""Dados de exemplo para demonstração (equipe e tarefas)."""
from .models import Member, Task, db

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


def seed(log=None) -> None:
    """Insere membros e tarefas de exemplo (a IA classifica prioridade e categoria)."""
    from .ai.classifier import get_classifier
    for n in MEMBROS:
        db.session.add(Member(name=n))
    clf = get_classifier()
    for titulo, horas in TAREFAS:
        p = clf.predict(titulo)
        db.session.add(Task(title=titulo, hours=horas, priority=p["priority"], category=p["category"]))
        if log:
            log(f"{titulo:55} -> {p['priority']:5} {p['category']}")
    db.session.commit()


def seed_if_empty() -> bool:
    if Member.query.count() or Task.query.count():
        return False
    seed()
    return True
