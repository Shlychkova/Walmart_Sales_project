from load_data import load_csv

def sales_by_store(rows):
    totals = {}
    for r in rows:
        store = r["Store"]
        totals[store] = totals.get(store, 0) + float(r["Weekly_Sales"])
    return totals

def count_rows(rows):
    return len(rows)


def total_sum(rows, field):
    return sum(float(r[field]) for r in rows)


def top_category(rows, cat_field, num_field):
    totals = {}
    for r in rows:
        cat = r[cat_field]
        val = float(r[num_field])
        totals[cat] = totals.get(cat, 0) + val
    return max(totals, key=totals.get)


def by_month(rows, date_field, num_field):
    totals = {}
    for r in rows:
        day, month, year = r[date_field].split("-")
        key = f"{year}-{month}"
        totals[key] = totals.get(key, 0) + float(r[num_field])
    return totals


def compare_groups(rows, cat_field, num_field, group_a, group_b):
    a = sum(float(r[num_field]) for r in rows if r[cat_field] == group_a)
    b = sum(float(r[num_field]) for r in rows if r[cat_field] == group_b)
    return {group_a: a, group_b: b}


def holiday_share(rows):

    total = total_sum(rows, "Weekly_Sales")
    holiday = sum(
        float(r["Weekly_Sales"]) for r in rows if r["Holiday_Flag"] == "1"
    )
    return holiday / total if total else 0


def average_sales_per_store(rows):
    total = total_sum(rows, "Weekly_Sales")
    stores = {r["Store"] for r in rows}
    return total / len(stores) if stores else 0


def write_answers(path, rows):
    by_m = by_month(rows, "Date", "Weekly_Sales")
    peak_month = max(by_m, key=by_m.get)
    cmp_ = compare_groups(rows, "Store", "Weekly_Sales", "1", "2")

    lines = [
        f"Строк в файле: {count_rows(rows)}",
        f"Общие продажи: {total_sum(rows, 'Weekly_Sales'):,.2f}",
        f"Магазин с наибольшими продажами: {top_category(rows, 'Store', 'Weekly_Sales')}",
        f"Пиковый месяц: {peak_month} ({by_m[peak_month]:,.2f})",
        f"Продажи магазина 1: {cmp_['1']:,.2f}",
        f"Продажи магазина 2: {cmp_['2']:,.2f}",
        f"Доля праздничных продаж: {holiday_share(rows):.2%}",
        f"Средние продажи на магазин: {average_sales_per_store(rows):,.2f}",
    ]
    text = "\n".join(lines)
    print(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    data = load_csv("data/Walmart_Sales.csv")
    write_answers("results/answers.txt", data)