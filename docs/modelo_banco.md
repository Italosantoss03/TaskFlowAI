# Modelo do Banco de Dados

```
members (1) ──────< tasks (N)
```
**members**: `id` PK, `name` VARCHAR(80) UNIQUE NOT NULL
**tasks**: `id` PK, `title` VARCHAR(160) NOT NULL, `description` TEXT, `category` (backend|frontend|banco|devops|docs), `priority` (alta|media|baixa), `hours` FLOAT > 0, `status` (pendente|andamento|concluida), `assignee_id` FK → members.id (nulo = sem responsável), `created_at` DATETIME

Ao remover um membro, suas tarefas ficam sem responsável (`assignee_id = NULL`).
