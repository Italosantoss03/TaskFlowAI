# Componente computacional avançado

## IA — classificação de tarefas
Dois pipelines scikit-learn (`TfidfVectorizer` com bigramas + `LogisticRegression`): um para prioridade (3 classes) e outro para categoria (5 classes). Treinados com ~120 frases em português (`app/ai/dataset.py`).
Métricas em validação cruzada de 5 folds (`GET /api/ai/metrics`): prioridade ≈ 0,67, categoria ≈ 0,83.
**Limitação:** dataset pequeno e escrito pela equipe; em produção seria preciso treinar com tarefas reais. O usuário sempre pode corrigir a sugestão.

## Computação quântica — QAOA
**Problema:** dividir tarefas (horas wᵢ) entre dois grupos de membros minimizando o desbalanceamento (problema de partição de números, NP-difícil). Cada tarefa é um qubit.
**Custo:** C(z) = (Σ wᵢ zᵢ − T)², com T a carga-alvo do grupo B.
**Circuito (p = 3 camadas):** H⊗ⁿ, depois alternar e^(−iγC) (fase) e e^(−iβΣX) (mistura). Ângulos (γ, β) otimizados com COBYLA (6 reinícios) minimizando ⟨C⟩. A medição escolhe, entre os 5 estados mais prováveis, o de menor custo.
Para k membros usa-se bisseção recursiva. Até 14 tarefas por grupo são simuladas; acima disso há fallback guloso.
**Execução:** simulação clássica de vetor de estado (2ⁿ amplitudes) — **não é hardware quântico real**. Resultado: `/api/optimize` retorna a distribuição, as cargas e P(estado ótimo) de cada execução.
