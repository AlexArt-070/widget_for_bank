from unittest.mock import MagicMock, patch

import pytest

from src.external_api import convert_to_rub


def test_convert_rub_no_api_call() -> None:
    """RUB конвертируется без обращения к API."""
    transaction = {
        "operationAmount": {
            "amount": "31957.58",
            "currency": {"code": "RUB"},
        }
    }
    with patch("src.external_api.requests.get") as mock_get:
        result = convert_to_rub(transaction)
        assert result == 31957.58
        mock_get.assert_not_called()


@patch("src.external_api.requests.get")
def test_convert_usd_to_rub(mock_get: MagicMock) -> None:
    """USD конвертируется через API."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"result": 7500.0}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "USD"},
        }
    }
    result = convert_to_rub(transaction)
    assert result == 7500.0
    assert isinstance(result, float)
    mock_get.assert_called_once()


@patch("src.external_api.requests.get")
def test_convert_eur_to_rub(mock_get: MagicMock) -> None:
    """EUR конвертируется через API."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"result": 8500.5}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "EUR"},
        }
    }
    result = convert_to_rub(transaction)
    assert result == 8500.5
    mock_get.assert_called_once()


@patch("src.external_api.requests.get")
def test_convert_api_error(mock_get: MagicMock) -> None:
    """Ошибка API (HTTPError) пробрасывается наружу."""
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("API error")
    mock_get.return_value = mock_response

    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "USD"},
        }
    }
    with pytest.raises(Exception, match="API error"):
        convert_to_rub(transaction)


@patch("src.external_api.requests.get")
def test_convert_missing_api_key(mock_get: MagicMock, monkeypatch: pytest.MonkeyPatch) -> None:
    """Если ключ не задан — ValueError."""
    monkeypatch.delenv("EXCHANGE_API_KEY", raising=False)

    transaction = {
        "operationAmount": {
            "amount": "100.00",
            "currency": {"code": "USD"},
        }
    }
    with pytest.raises(ValueError, match="EXCHANGE_API_KEY"):
        convert_to_rub(transaction)
    mock_get.assert_not_called()
