def filter_by_state(data: list[dict], state: str = "EXECUTED") -> list[dict]:
    """Возвращает новый список словарей, отфильтрованный по ключу state."""
    result = []
    for item in data:
        if item.get("state") == state:
            result.append(item)
    return result


def sort_by_date(data: list[dict], reverse: bool = True) -> list[dict]:
    """Возвращает новый список, отсортированный по дате."""
    return sorted(data, key=lambda x: x["date"], reverse=reverse)
