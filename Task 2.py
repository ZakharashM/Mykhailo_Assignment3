deposit_account = {
"client_id": "C1025",
"balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True
}

# b = deposit_account.get("balance")
# c = deposit_account.get("interest_rate")
# d = b*c
# print(d)

# deposit_account["balance"] = 5400.0
# print(deposit_account)

# deposit_account["last_update_type"] = "interest accrual"
# print(deposit_account)

deposit_account["is_active"] = False
print(deposit_account)