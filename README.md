# Виджет банковских операций

## Описание проекта
Проект представляет собой бэкенд для виджета личного кабинета клиента банка. 
Он позволяет маскировать номера карт и счетов, обрабатывать даты, а также фильтровать и сортировать банковские операции.

## Установка и настройка

Для запуска проекта вам понадобятся **Python** и менеджер зависимостей **Poetry**. Вот пошаговая инструкция, как это сделать с нуля.

### Шаг 1. Установите Python
Проект работает на Python версии **3.14 или выше**.
1. Перейдите на [официальный сайт Python](https://www.python.org/downloads/).
2. Скачайте и установите версию для вашей ОС (Windows, macOS или Linux).
3. **Важно:** при установке на Windows обязательно поставьте галочку **"Add Python to PATH"**.
4. Проверьте, что Python установился. Откройте терминал и введите:
   ```bash
   python --version
   ```
   *(Вы должны увидеть версию 3.14+).*

### Шаг 2. Установите Poetry
Poetry — это инструмент для управления библиотеками проекта.
1. Откройте терминал.
2. Выполните команду для установки (для Linux/macOS):
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```
   *(Если у вас Windows, воспользуйтесь [инструкцией с официального сайта](https://python-poetry.org/docs/#installing-with-the-official-installer)).*
3. Проверьте установку:
   ```bash
   poetry --version
   ```

### Шаг 3. Скачайте проект (клонирование)
1. Откройте терминал и перейдите в папку, где будет храниться проект.
2. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/AlexArt-070/widget_for_bank.git
   ```
3. Перейдите в папку с проектом:
   ```bash
   cd widget_for_bank
   ```

### Шаг 4. Установите зависимости
Все нужные библиотеки уже прописаны в файле `pyproject.toml`.
1. Находясь в папке проекта, выполните:
   ```bash
   poetry install
   ```
   *Эта команда создаст виртуальное окружение и установит все пакеты.*

### Шаг 5. Активируйте виртуальное окружение
1. Чтобы начать работать с кодом, выполните:
   ```bash
   poetry shell
   ```
   *(После этого в начале строки терминала появится название окружения).*

## Использование

Примеры вызова функций:

1. **Маскировка карты:** get_mask_card_number("7000792289606361") -> "7000 79** **** 6361"

2. **Маскировка счета:** get_mask_account("73654108430135874305") -> "**4305"

3. **Маскировка по строке:** mask_account_card("Visa Platinum 7000792289606361") -> "Visa Platinum 7000 79** **** 6361"

4. **Фильтрация операций:** filter_by_state(data, 'CANCELED')

5. **Сортировка по дате:** sort_by_date(data)

## Генераторы

Модуль `src.generators` содержит функции для работы с большими объемами транзакций через генераторы.

### filter_by_currency
Фильтрует транзакции по коду валюты и возвращает итератор.

```python
from src.generators import filter_by_currency

usd_transactions = filter_by_currency(transactions, "USD")
for transaction in usd_transactions:
    print(transaction)
```

### transaction_descriptions
Генератор описаний транзакций.

```python
from src.generators import transaction_descriptions

for description in transaction_descriptions(transactions):
    print(description)
```

### card_number_generator
Генератор номеров карт в заданном диапазоне.

```python
from src.generators import card_number_generator

for card in card_number_generator(1, 5):
    print(card)
# 0000 0000 0000 0001
# 0000 0000 0000 0002
# ...
```

## Декоратор log

Модуль `src.decorators` содержит декоратор `log` для логирования вызовов функций.

### Использование

```python
from src.decorators import log

@log(filename="mylog.txt")
def my_function(x, y):
    return x + y

my_function(1, 2)  # В файл mylog.txt запишется: my_function ok
```

Если filename не указан, логи выводятся в консоль:

```python
@log()
def divide(a, b):
    return a / b

divide(1, 0)  # В консоль: divide error: division by zero. Inputs: (1, 0), {}
```

## Работа с JSON и конвертация валют

### utils.read_json_file

Читает JSON-файл и возвращает список словарей с транзакциями.

```python
from src.utils import read_json_file

transactions = read_json_file("data/operations.json")
```

Если файл не найден, пустой или содержит не список — возвращает [].

### external_api.convert_to_rub

Конвертирует сумму транзакции в рубли. Для RUB возвращает сумму без запроса к API, для USD/EUR — обращается к apilayer API.

```python
from src.external_api import convert_to_rub

transaction = {
    "operationAmount": {
        "amount": "100.00",
        "currency": {"code": "USD"}
    }
}
rub_amount = convert_to_rub(transaction)
```

### Настройка окружения

Скопируйте .env.template в .env и укажите свой API-ключ:

```python
cp .env.template .env
# затем отредактируйте .env, вписав EXCHANGE_API_KEY
```
