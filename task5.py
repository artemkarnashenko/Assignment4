sales_data = [
    {"product": "Смартфон", "category": "Електроніка", "quantity": 1, "price": 15000},
    {"product": "Книга 'Python для всіх'", "category": "Книги", "quantity": 2, "price": 700},
    {"product": "Навушники", "category": "Електроніка", "quantity": 2, "price": 2500},
    {"product": "Чайник", "category": "Побутова техніка", "quantity": 1, "price": 1200},
    {"product": "Книга 'Алгоритми'", "category": "Книги", "quantity": 1, "price": 900},
    {"product": "Ноутбук", "category": "Електроніка", "quantity": 1, "price": 32000},
    {"product": "Пилосос", "category": "Побутова техніка", "quantity": 1, "price": 4000}
]
category_report = {}
for sale in sales_data:
    category = sale["category"]
    quantity = sale["quantity"]
    price = sale["price"]
    revenue = quantity * price  # сума за цей товар
    if category not in category_report:
        category_report[category] = {
            "total_revenue": 0,
            "total_items_sold": 0
        }
    category_report[category]["total_revenue"] += revenue
    category_report[category]["total_items_sold"] += quantity
    print(f"Обробляю: {sale['product']} → +{revenue} грн до '{category}'")
print("\n=== Звіт по категоріях ===")
for cat, data in category_report.items():
    print(f"Категорія: {cat}")
    print(f"  Загальний дохід: {data['total_revenue']} грн")
    print(f"  Продано одиниць: {data['total_items_sold']}")
    print("-" * 30)
max_category = max(category_report, key=lambda c: category_report[c]["total_revenue"])
print(f"\nНайприбутковіша категорія: {max_category} 💰")