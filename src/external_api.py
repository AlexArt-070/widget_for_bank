import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.apilayer.com/exchangerates_data/convert"


def convert_to_rub(transaction: dict[str, Any]) -> float:
    """
    Конвертирует сумму транзакции в рубли.

    Если валюта транзакции — RUB, возвращает сумму как float.
    Если USD или EUR — запрашивает курс через apilayer API и возвращает
    сконвертированную сумму в рублях.
    """
    amount_data = transaction["operationAmount"]
    amount = float(amount_data["amount"])
    currency = amount_data["currency"]["code"]

    if currency == "RUB":
        return amount

    api_key = os.getenv("EXCHANGE_API_KEY")
    if not api_key:
        raise ValueError("EXCHANGE_API_KEY не задан в .env")

    response = requests.get(
        API_URL,
        headers={"apikey": api_key},
        params={"from": currency, "to": "RUB", "amount": amount},
        timeout=10,
    )
    response.raise_for_status()
    result = response.json()["result"]
    return float(result)
