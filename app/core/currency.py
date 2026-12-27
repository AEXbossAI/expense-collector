"""Код валюты в одном написании для базы, имён файлов, курса и доски Monday.

Модель пишет валюту так, как она стоит в тексте. Израильтяне пишут
шекель как `NIS`, а ISO-код у него `ILS`. 22.12.2026 сообщение
«6,927 nis» легло в базу с валютой `NIS`: курс не нашёлся ни в ECB, ни
в НБГ, а доска Monday отвергала строку (варианта `NIS` в колонке
Currency нет), и очередь записи стояла пять дней.
"""
from __future__ import annotations

# Неофициальное написание → ISO 4217.
_ALIASES = {
    "NIS": "ILS",
}


def canonical(currency: str | None) -> str | None:
    """Верхний регистр без пробелов, известные синонимы заменены на ISO-код.

    Остальное возвращается как есть: решать, годится ли код для курса,
    будет `fx.normalize_currency`, а терять то, что прочла модель, нельзя.
    """
    if not currency:
        return None
    code = currency.strip().upper()
    if not code:
        return None
    return _ALIASES.get(code, code)
