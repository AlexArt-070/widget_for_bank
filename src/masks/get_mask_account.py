def get_mask_account(account_number: str) -> str:
    """Функция маскировки счета банковской карты"""

    return f"**{account_number[-4:]}"
