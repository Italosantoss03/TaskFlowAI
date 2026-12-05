FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV DATABASE_URL=sqlite:////data/taskflow.db
# Carrega equipe/tarefas de exemplo se o banco estiver vazio (desative com SEED_DEMO=0)
ENV SEED_DEMO=1
VOLUME /data
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "1", "run:app"]
