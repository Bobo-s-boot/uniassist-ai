"""Пошук фрагментів конспектів і методичок, релевантних запитанню студента (UNIAI-5)."""
import re
from dataclasses import dataclass


@dataclass
class Fragment:
    source: str  # назва документа-джерела
    text: str


def _words(text: str) -> set[str]:
    return {w for w in re.findall(r"\w+", text.lower()) if len(w) > 2}


def find_fragments(question: str, fragments: list[Fragment], limit: int = 3) -> list[Fragment]:
    """Повертає до `limit` фрагментів, що мають найбільше спільних слів із запитанням."""
    q = _words(question)
    if not q:
        return []
    scored = [(len(q & _words(f.text)), f) for f in fragments]
    scored = [s for s in scored if s[0] > 0]
    scored.sort(key=lambda s: s[0], reverse=True)
    return [f for _, f in scored[:limit]]
