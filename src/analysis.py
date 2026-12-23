from load_data import load_csv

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
        month = r[date_field][:7]  # если формат YYYY-MM-DD
        totals[month] = totals.get(month, 0) + float(r[num_field])
    return totals