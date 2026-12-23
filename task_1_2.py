api_response = {
    "status": "ok",
    "data": [
        {"id": 101, "username": "alex", "is_active": True, "profile": {"balance": 1500.50, "currency": "RUB"}},
        {"id": 102, "username": "maria", "is_active": False, "profile": {"balance": 5000.00, "currency": "RUB"}},
        {"id": 103, "username": "ivan", "is_active": True, "profile": None},
        {"id": 104, "username": "elena", "is_active": True},
        {"id": 105, "username": "dmitry", "is_active": True, "profile": {"balance": "2300.00", "currency": "USD"}},
        {"id": 106, "username": "olga", "is_active": True, "profile": {"balance": "0.00", "currency": "RUB"}},
        {"id": 107, "username": "petr", "is_active": True, "profile": {"balance": "500.5", "currency": "RUB"}},
        {"id": 108, "username": "broken", "is_active": True, "profile": {"balance": "N/A", "currency": "RUB"}},
    ]
}

def calculate_total_rub_balance(response: dict) -> float:
    total=0
    for user in response["data"]:
        is_active=user.get("is_active", False)
        if not isinstance(is_active, bool):
            continue
        profile = user.get("profile", None)
        if not isinstance(profile, dict):
            continue
        currency = profile.get("currency", False) 
        if not isinstance(currency, str):
            continue 
        balance = profile.get("balance", False)
        if not isinstance(balance, (str, int, float)):
            continue
        if is_active and currency== "RUB":
            try: 
                bal = float(balance) 
            except (ValueError, TypeError): 
                continue
            total+=bal
    return total        

print(calculate_total_rub_balance(api_response))