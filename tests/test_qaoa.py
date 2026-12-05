import numpy as np
from app.quantum.qaoa import assign, cost_vector, qaoa_state, run_qaoa


def test_state_is_normalized():
    costs = cost_vector([3, 2, 4, 1], 5)
    st = qaoa_state(costs / costs.max(), 4, [0.4, 0.7], [0.3, 0.9])
    assert abs(np.sum(np.abs(st) ** 2) - 1) < 1e-9


def test_qaoa_finds_balanced_split():
    r = run_qaoa([4, 3, 2, 1, 5, 3], target=9)
    assert r["cost"] == r["optimal_cost"] == 0
    assert r["prob_optimal"] > 1 / 2 ** 6  # melhor que sorteio aleatório


def test_assign_covers_all_tasks_once():
    tasks = [(i, w) for i, w in enumerate([5, 3, 8, 2, 6, 4, 7])]
    res = assign(tasks, [10, 11, 12])
    got = sorted(t for v in res.values() for t in v)
    assert got == list(range(7))
    loads = [sum(dict(tasks)[t] for t in v) for v in res.values()]
    assert max(loads) - min(loads) <= 4


def test_single_member_gets_everything():
    assert assign([(1, 2), (2, 3)], [9]) == {9: [1, 2]}
