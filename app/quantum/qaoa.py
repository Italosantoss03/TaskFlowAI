"""Distribuição de tarefas com QAOA (Quantum Approximate Optimization Algorithm).

Simulador de vetor de estado em NumPy (sem hardware quântico, sem Qiskit).

Problema: dado um conjunto de tarefas com horas estimadas w_i, dividir em dois
grupos cuja carga fique proporcional ao número de membros de cada grupo.
Cada tarefa é um qubit: |0> -> grupo A, |1> -> grupo B.

Hamiltoniano de custo (diagonal na base computacional):
    C(z) = (sum_i w_i * z_i - T)^2,   T = carga desejada do grupo B

Circuito (p camadas):
    |psi> = prod_l [ exp(-i*beta_l*sum X_i) * exp(-i*gamma_l*C) ] H^n |0>^n
Os ângulos (gamma, beta) são otimizados classicamente (COBYLA) para minimizar <C>.
Para k membros, aplica-se bisseção recursiva.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize

MAX_QUBITS = 14


def cost_vector(weights: list[float], target: float) -> np.ndarray:
    n = len(weights)
    idx = np.arange(2 ** n)
    load = np.zeros(2 ** n)
    for i, w in enumerate(weights):
        load += w * ((idx >> i) & 1)
    return (load - target) ** 2


def _apply_rx_all(state: np.ndarray, n: int, beta: float) -> np.ndarray:
    c, s = np.cos(beta), -1j * np.sin(beta)
    for i in range(n):
        psi = state.reshape(2 ** (n - 1 - i), 2, 2 ** i)
        a, b = psi[:, 0, :], psi[:, 1, :]
        psi = np.stack((c * a + s * b, s * a + c * b), axis=1)
        state = psi.reshape(-1)
    return state


def qaoa_state(costs: np.ndarray, n: int, gammas, betas) -> np.ndarray:
    state = np.full(2 ** n, 1 / np.sqrt(2 ** n), dtype=complex)  # H^n |0>
    for g, b in zip(gammas, betas):
        state = state * np.exp(-1j * g * costs)   # camada de custo
        state = _apply_rx_all(state, n, b)         # camada de mistura
    return state


def run_qaoa(weights: list[float], target: float, p: int = 3,
             restarts: int = 6, seed: int = 7) -> dict:
    """Roda QAOA e devolve o melhor bitstring encontrado."""
    n = len(weights)
    if n > MAX_QUBITS:
        raise ValueError(f"máximo de {MAX_QUBITS} qubits")
    costs = cost_vector(weights, target)
    scale = costs.max() or 1.0
    norm = costs / scale
    rng = np.random.default_rng(seed)

    def expectation(params):
        st = qaoa_state(norm, n, params[:p], params[p:])
        return float(np.real(np.sum(np.abs(st) ** 2 * norm)))

    best = None
    for _ in range(restarts):
        x0 = rng.uniform(0, np.pi, 2 * p)
        res = minimize(expectation, x0, method="COBYLA", options={"maxiter": 200})
        if best is None or res.fun < best.fun:
            best = res

    st = qaoa_state(norm, n, best.x[:p], best.x[p:])
    probs = np.abs(st) ** 2
    # Medição: entre os 5 estados mais prováveis, escolhe o de menor custo real
    top = np.argsort(probs)[::-1][:5]
    winner = int(min(top, key=lambda k: costs[k]))
    optimum = int(np.argmin(costs))
    return {
        "bits": [(winner >> i) & 1 for i in range(n)],
        "cost": float(costs[winner]),
        "optimal_cost": float(costs[optimum]),
        "expectation": float(best.fun * scale),
        "prob_optimal": float(probs[optimum]),
        "qubits": n,
        "layers": p,
    }


def assign(tasks: list[tuple[int, float]], member_ids: list[int], p: int = 3,
           log: list | None = None) -> dict[int, list[int]]:
    """Distribui tarefas [(id, horas)] entre membros por bisseção recursiva com QAOA."""
    if log is None:
        log = []
    if not member_ids:
        return {}
    if len(member_ids) == 1:
        return {member_ids[0]: [t for t, _ in tasks]}
    if not tasks:
        return {m: [] for m in member_ids}

    k = len(member_ids)
    k_b = k // 2
    left, right = member_ids[k_b:], member_ids[:k_b]  # A recebe a maior metade
    total = sum(w for _, w in tasks)
    target = total * len(right) / k

    if len(tasks) <= MAX_QUBITS:
        r = run_qaoa([w for _, w in tasks], target, p=p)
        log.append({k_: v for k_, v in r.items() if k_ != "bits"} | {"method": "QAOA"})
        grp_a = [t for (t, _), bit in zip(tasks, r["bits"]) if bit == 0]
        grp_b = [t for (t, _), bit in zip(tasks, r["bits"]) if bit == 1]
    else:
        grp_b, grp_a = [], []
        load_b, load_a = 0.0, 0.0
        for tid, w in sorted(tasks, key=lambda x: -x[1]):
            if load_b / max(len(right), 1) <= load_a / max(len(left), 1):
                grp_b.append(tid); load_b += w
            else:
                grp_a.append(tid); load_a += w
        log.append({"method": "guloso (mais de %d tarefas)" % MAX_QUBITS})

    weights = dict(tasks)
    out = assign([(t, weights[t]) for t in grp_a], left, p, log)
    out.update(assign([(t, weights[t]) for t in grp_b], right, p, log))
    return out
