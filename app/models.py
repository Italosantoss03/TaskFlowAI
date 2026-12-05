from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Member(db.Model):
    __tablename__ = "members"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False, unique=True)
    tasks = db.relationship("Task", back_populates="assignee")

    def to_dict(self):
        return {"id": self.id, "name": self.name,
                "load_hours": sum(t.hours for t in self.tasks if t.status != "concluida")}


class Task(db.Model):
    __tablename__ = "tasks"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(160), nullable=False)
    description = db.Column(db.Text, default="")
    category = db.Column(db.String(20), nullable=False, default="backend")
    priority = db.Column(db.String(10), nullable=False, default="media")
    hours = db.Column(db.Float, nullable=False, default=2)
    status = db.Column(db.String(15), nullable=False, default="pendente")
    assignee_id = db.Column(db.Integer, db.ForeignKey("members.id"), nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    assignee = db.relationship("Member", back_populates="tasks")

    def to_dict(self):
        return {"id": self.id, "title": self.title, "description": self.description,
                "category": self.category, "priority": self.priority, "hours": self.hours,
                "status": self.status, "assignee_id": self.assignee_id,
                "assignee": self.assignee.name if self.assignee else None,
                "created_at": self.created_at.isoformat() if self.created_at else None}
