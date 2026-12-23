import numpy as np
from load_data import load_csv


def numpy_part(rows):
    sales = np.array([float(r["Weekly_Sales"]) for r in rows])
    print("shape:", sales.shape)
    print("mean:", sales.mean(), "max:", sales.max())

    above = sales[sales > sales.mean()]
    print("выше среднего:", len(above))

    table = np.array([[float(r["Weekly_Sales"]), float(r["Temperature"])] for r in rows])
    print("table.shape:", table.shape)
    print(table[:3, :2])

    print("min:", sales.min())
    print("median:", np.median(sales))
    print("std:", sales.std())
    print("sum:", sales.sum())
    print("sorted first 5:", np.sort(sales)[:5])

    mask = (sales > sales.mean()) & (sales < sales.max())
    print("между средним и максимумом:", sales[mask].shape[0])


    col_sales = table[:, 0]
    col_temp = table[:, 1]
    print("mean sales:", col_sales.mean())
    print("mean temp:", col_temp.mean())


    sales_per_temp = col_sales / col_temp
    print("mean sales/temp:", sales_per_temp.mean())


    z = (sales - sales.mean()) / sales.std()
    print("z-score first 5:", z[:5])
    print("|z| > 1:", len(z[np.abs(z) > 1]))



    group_a = sales[stores == uniq[0]]
    group_b = sales[stores == uniq[1]]
    print(uniq[0], "mean:", group_a.mean(), "|", uniq[1], "mean:", group_b.mean())
    print("разница средних:", group_a.mean() - group_b.mean())

    return {
        "shape": sales.shape,
        "mean": sales.mean(),
        "max": sales.max(),
        "above_mean": len(above),
        "sum": sales.sum(),
    }


if __name__ == "__main__":
    data = load_csv("data/Walmart_Sales.csv")
    numpy_part(data)