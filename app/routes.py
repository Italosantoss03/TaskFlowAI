from flask import Blueprint, jsonify, render_template, request

from .ai.classifier import get_classifier
from .models import Member, Task, db
from .quantum.qaoa import assign

bp = Blueprint("main", __name__)

PRIORITIES = {"alta", "media", "baixa"}
CATEGORIES = {"backend", "frontend", "banco", "devops", "docs"}
STATUSES = {"pendente", "andamento", "concluida"}


def _err(msg, code=400):
    return jsonify({"error": msg}), code


@bp.get("/")
def index():
    return render_template("index.html")


@bp.get("/api/health")
def health():
    return {"status": "ok"}


# ---------- Membros ----------
@bp.get("/api/members")
def list_members():
    return jsonify([m.to_dict() for m in Member.query.order_by(Member.id)])


@bp.post("/api/members")
def create_member():
    name = (request.get_json(silent=True) or {}).get("name", "").strip()
    if not name:
        return _err("name é obrigatório")
    if Member.query.filter_by(name=name).first():
        return _err("membro já existe", 409)
    m = Member(name=name)
    db.session.add(m)
    db.session.commit()
    return jsonify(m.to_dict()), 201


@bp.delete("/api/members/<int:mid>")
def delete_member(mid):
    m = db.get_or_404(Member, mid)
    for t in m.tasks:
        t.assignee_id = None
    db.session.delete(m)
    db.session.commit()
    return "", 204


# ---------- Tarefas ----------
@bp.get("/api/tasks")
def list_tasks():
    q = Task.query
    for f in ("status", "priority", "category"):
        if request.args.get(f):
            q = q.filter(getattr(Task, f) == request.args[f])
    return jsonify([t.to_dict() for t in q.order_by(Task.id)])


@bp.post("/api/tasks")
def create_task():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return _err("title é obrigatório")
    text = f"{title}. {data.get('description', '')}"
    pred = get_classifier().predict(text)  # IA preenche o que o usuário não informou
    priority = data.get("priority") or pred["priority"]
    category = data.get("category") or pred["category"]
    if priority not in PRIORITIES or category not in CATEGORIES:
        return _err("priority/category inválidos")
    try:
        hours = float(data.get("hours") or pred["suggested_hours"])
    except ValueError:
        return _err("hours inválido")
    if hours <= 0:
        return _err("hours deve ser > 0")
    t = Task(title=title, description=data.get("description", ""), priority=priority,
             category=category, hours=hours)
    db.session.add(t)
    db.session.commit()
    return jsonify(t.to_dict()), 201


@bp.put("/api/tasks/<int:tid>")
def update_task(tid):
    t = db.get_or_404(Task, tid)
    data = request.get_json(silent=True) or {}
    if "status" in data:
        if data["status"] not in STATUSES:
            return _err("status inválido")
        t.status = data["status"]
    if "assignee_id" in data:
        if data["assignee_id"] is not None and not db.session.get(Member, data["assignee_id"]):
            return _err("membro não existe", 404)
        t.assignee_id = data["assignee_id"]
    for f in ("title", "description"):
        if f in data:
            setattr(t, f, data[f])
    if "priority" in data and data["priority"] in PRIORITIES:
        t.priority = data["priority"]
    if "hours" in data and float(data["hours"]) > 0:
        t.hours = float(data["hours"])
    db.session.commit()
    return jsonify(t.to_dict())


@bp.delete("/api/tasks/<int:tid>")
def delete_task(tid):
    db.session.delete(db.get_or_404(Task, tid))
    db.session.commit()
    return "", 204


# ---------- IA ----------
@bp.post("/api/classify")
def classify():
    text = (request.get_json(silent=True) or {}).get("text", "").strip()
    if not text:
        return _err("text é obrigatório")
    return jsonify(get_classifier().predict(text))


@bp.get("/api/ai/metrics")
def ai_metrics():
    return jsonify(get_classifier().evaluate())


# ---------- Quântico ----------
@bp.post("/api/optimize")
def optimize():
    """Distribui tarefas pendentes sem dono entre os membros usando QAOA."""
    data = request.get_json(silent=True) or {}
    members = Member.query.order_by(Member.id).all()
    if not members:
        return _err("cadastre ao menos um membro")
    tasks = Task.query.filter(Task.status != "concluida").all()
    if data.get("only_unassigned", True):
        tasks = [t for t in tasks if t.assignee_id is None]
    if not tasks:
        return _err("nenhuma tarefa para distribuir")

    log: list = []
    result = assign([(t.id, t.hours) for t in tasks], [m.id for m in members],
                    p=int(data.get("layers", 3)), log=log)
    by_id = {t.id: t for t in tasks}
    loads = {}
    for mid, tids in result.items():
        loads[mid] = sum(by_id[t].hours for t in tids)
        if data.get("apply", True):
            for t in tids:
                by_id[t].assignee_id = mid
    db.session.commit()
    return jsonify({
        "assignment": {str(m): tids for m, tids in result.items()},
        "loads": {str(m): h for m, h in loads.items()},
        "imbalance": max(loads.values()) - min(loads.values()),
        "quantum_log": log,
    })
