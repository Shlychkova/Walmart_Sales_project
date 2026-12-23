import csv

def load_csv(path):
    with open(path, newline='', encoding='utf-8') as table:
        reader = csv.DictReader(table)
        rows = list(reader)
    return rows

if __name__ == "__main__":
    data = load_csv("data/Walmart_Sales.csv")
    print(f"Количество загруженных строк: {len(data)}")