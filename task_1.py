api_response = {
    "status": "ok",
    "data": [
        {"id": 101, "username": "alex", "is_active": True, "profile": {"balance": 1500.50, "currency": "RUB"}},
        {"id": 102, "username": "maria", "is_active": False, "profile": {"balance": 5000.00, "currency": "RUB"}},
        {"id": 103, "username": "ivan", "is_active": True, "profile": None},
        {"id": 104, "username": "elena", "is_active": True},
        {"id": 105, "username": "dmitry", "is_active": True, "profile": {"balance": "2300.00", "currency": "USD"}},
    ]
}

# print(api_response["data"])

def get_active_rub_users(response: dict) -> list[str]:
    resp=[]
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
        if not isinstance(balance, str) and not isinstance(balance, int) and not isinstance(balance, float):
            continue
        if is_active and currency== "RUB" and float(balance) >0:
            resp.append(user.get("username", None))
    return resp        

print(get_active_rub_users(api_response))
