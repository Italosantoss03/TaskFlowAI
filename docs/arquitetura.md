# Arquitetura

```
 Navegador (HTML/CSS/JS)
        │  JSON / HTTP
        ▼
 Flask (app/routes.py) ──► SQLAlchemy ──► SQLite (data/taskflow.db)
        │
        ├──► app/ai/classifier.py     (scikit-learn: TF-IDF + LogisticRegression)
        └──► app/quantum/qaoa.py      (NumPy/SciPy: simulador QAOA)
```
Arquitetura em camadas: apresentação (templates/static), API (routes), domínio/dados (models) e serviços avançados (ai, quantum). Os serviços de IA e quântico são independentes do Flask e testados isoladamente.

## Decisões
- **Flask + SQLite:** simples de instalar e demonstrar; `DATABASE_URL` permite trocar por Postgres.
- **Classificador treinado no start:** dataset pequeno em português (app/ai/dataset.py), treino em milissegundos, sem arquivo de modelo para versionar.
- **Simulador quântico próprio:** sem dependência de hardware ou conta em nuvem, determinístico (seed fixa).
