import matplotlib as plt
from load_data import load_csv
from analysis import sales_by_month, sales_by_store, month_key


def make_charts(rows):
    os.makedirs("charts", exist_ok=True)   

    by_m = by_month(rows, "Date", "Weekly_Sales")
    months = sorted(by_m)
    vals = [by_m[m] for m in months]
    fig, ax = plt.subplots()
    ax.plot(months, vals, marker="o")
    ax.set_title("Продажи по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Продажи")
    plt.setp(ax.get_xticklabels(), rotation=45)
    fig.savefig("charts/monthly.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    by_store = sales_by_store(rows)
    top = sorted(by_store.items(), key=lambda kv: kv[1], reverse=True)[:10]
    names = [k for k, _ in top]
    values = [v for _, v in top]
    fig, ax = plt.subplots()
    ax.bar(names, values)
    ax.set_ylim(bottom=0)
    ax.set_title("Топ-10 магазинов по продажам")
    ax.set_xlabel("Магазин")
    ax.set_ylabel("Продажи")
    fig.savefig("charts/by_store.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    sales = [float(r["Weekly_Sales"]) for r in rows]
    fig, ax = plt.subplots()
    ax.hist(sales, bins=30)
    ax.set_title("Распределение недельных продаж")
    ax.set_xlabel("Недельные продажи")
    ax.set_ylabel("Частота")
    fig.savefig("charts/sales_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    temps = [float(r["Temperature"]) for r in rows]
    fig, ax = plt.subplots()
    ax.scatter(temps, sales, s=8, alpha=0.5)
    ax.set_title("Продажи и температура")
    ax.set_xlabel("Температура")
    ax.set_ylabel("Недельные продажи")
    fig.savefig("charts/sales_vs_temp.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_charts(load_csv("data/Walmart_Sales.csv"))