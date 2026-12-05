"""Classificador de tarefas (IA): TF-IDF + Regressão Logística (scikit-learn).

Dois modelos treinados no start a partir de app/ai/dataset.py:
  - prioridade: alta | media | baixa
  - categoria: backend | frontend | banco | devops | docs
"""
from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

from .dataset import CATEGORY_DATA, PRIORITY_DATA, DEFAULT_HOURS


def _build():
    return make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, strip_accents="unicode",
                        lowercase=True),
        LogisticRegression(max_iter=1000, C=8.0),
    )


class TaskClassifier:
    def __init__(self):
        self.priority = _build()
        self.category = _build()
        self._fit()

    def _fit(self):
        self.priority.fit(*zip(*PRIORITY_DATA))
        self.category.fit(*zip(*CATEGORY_DATA))

    def predict(self, text: str) -> dict:
        pr = self.priority.predict_proba([text])[0]
        ca = self.category.predict_proba([text])[0]
        cat = self.category.classes_[ca.argmax()]
        return {
            "priority": self.priority.classes_[pr.argmax()],
            "priority_confidence": round(float(pr.max()), 3),
            "category": cat,
            "category_confidence": round(float(ca.max()), 3),
            "suggested_hours": DEFAULT_HOURS[cat],
        }

    def evaluate(self) -> dict:
        """Acurácia média em validação cruzada (5 folds)."""
        def cv(model, data):
            x, y = zip(*data)
            return float(cross_val_score(_build(), x, y, cv=5).mean())
        return {"priority_accuracy": round(cv(self.priority, PRIORITY_DATA), 3),
                "category_accuracy": round(cv(self.category, CATEGORY_DATA), 3)}


_instance: TaskClassifier | None = None


def get_classifier() -> TaskClassifier:
    global _instance
    if _instance is None:
        _instance = TaskClassifier()
    return _instance
