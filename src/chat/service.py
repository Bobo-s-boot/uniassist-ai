"""Сервіс AI-чату: відповідь на запитання за навчальними матеріалами (UNIAI-5).

Повна інтеграція мовної моделі виконується в завданні UNIAI-10; у цьому інкременті
відповідь складається зі знайдених фрагментів із посиланням на джерело.
"""
from src.chat.retriever import Fragment, find_fragments

FALLBACK = "На жаль, у завантажених матеріалах немає відповіді на це запитання. Зверніться до викладача або деканату."


def answer(question: str, fragments: list[Fragment]) -> dict:
    if not question.strip():
        return {"answer": "Будь ласка, введіть запитання.", "sources": []}
    found = find_fragments(question, fragments)
    if not found:
        return {"answer": FALLBACK, "sources": []}
    return {
        "answer": "\n".join(f.text for f in found),
        "sources": sorted({f.source for f in found}),
    }
