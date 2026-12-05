# Manual Técnico
- Stack: Python 3.12, Flask 3, Flask-SQLAlchemy, SQLite, scikit-learn, NumPy, SciPy, Gunicorn, Docker.
- Entrada: `run.py` → `create_app()` em `app/__init__.py` (cria tabelas no start).
- Config: variável `DATABASE_URL` (padrão `sqlite:///data/taskflow.db`).
- Testes: `python -m pytest -q` (api, IA, quântico; banco em memória).
- Segurança: entradas validadas nas rotas; a interface escapa HTML; sem autenticação (escopo acadêmico).
- Ver também: [arquitetura](arquitetura.md), [modelo do banco](modelo_banco.md), [IA e quântico](componente_ia_quantico.md).
