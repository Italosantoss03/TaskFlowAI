from app.ai.classifier import get_classifier


def test_priority_high():
    assert get_classifier().predict("sistema fora do ar urgente em producao")["priority"] == "alta"


def test_category_db():
    assert get_classifier().predict("otimizar consulta sql com indice na tabela")["category"] == "banco"


def test_cross_validation_accuracy():
    m = get_classifier().evaluate()
    assert m["priority_accuracy"] > 0.6 and m["category_accuracy"] > 0.7
