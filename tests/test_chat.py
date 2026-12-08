from src.chat.retriever import Fragment
from src.chat.service import FALLBACK, answer

MATERIALS = [
    Fragment("Методичка ЛР3.pdf", "Нормалізація бази даних усуває надлишковість даних."),
    Fragment("Конспект лекції 5.pdf", "Третя нормальна форма вимагає відсутності транзитивних залежностей."),
]


def test_answer_contains_source():
    res = answer("Що таке нормальна форма бази даних?", MATERIALS)
    assert res["sources"]
    assert FALLBACK not in res["answer"]


def test_empty_question():
    assert answer("   ", MATERIALS)["sources"] == []


def test_no_sources_found():
    assert answer("Розклад футбольних матчів", MATERIALS)["answer"] == FALLBACK
