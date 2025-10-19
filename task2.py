deposit_account = {
    "client_id": "C1025",
    "balance": 5000.0,
    "currency": "UAH",
    "interest_rate": 0.08,  # 8% річних
    "is_active": True
}
interest = deposit_account["balance"] * deposit_account["interest_rate"]
print("Нараховані відсотки за рік:", interest, deposit_account["currency"])
deposit_account["balance"] = deposit_account["balance"] + interest
print("Новий баланс:", deposit_account["balance"], deposit_account["currency"])
deposit_account["last_update_type"] = "interest accrual"
deposit_account["is_active"] = False
next_year_balance = deposit_account["balance"] * (1 + deposit_account["interest_rate"])
deposit_account["possible_next_year_balance"] = round(next_year_balance, 2)
print("\n=== Оновлені дані про вклад ===")
for key, value in deposit_account.items():
    print(key, ":", value)
print("\nЯкби не закрив рахунок, мав би ще більше 😅")