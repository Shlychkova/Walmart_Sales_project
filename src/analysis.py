from load_data import load_csv

def count_rows(rows):
    return len(rows)

def total_sum(rows, field):
    return sum(float(r[field]) for r in rows)