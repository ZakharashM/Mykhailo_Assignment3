deposit_account = {
"client_id": "C1025",
"balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True
}

b = deposit_account.get("balance")
c = deposit_account.get("interest_rate")
d = b*c
deposit_account["balance"] = b + d
deposit_account["last_update_type"] = "interest accrual"
deposit_account["is_active"] = False
print(deposit_account)
if deposit_account["is_active"] == False:
    print("Клієнт більше не користується послугами банку")
else:
    print("Клієнт все ще користується послугами банку")