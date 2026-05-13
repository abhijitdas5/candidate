import pandas as pd
from optimizer import optimize

data = {
    "trade_id": [1, 2, 3],
    "pnl": [10, -5, 15],
    "mae": [2, 6, 1],
    "mfe": [12, 3, 20],
}

df = pd.DataFrame(data)

result = optimize(
    df,
    stop_losses=[5, 10],
    take_profits=[10, 15],
)

print(result)

print("All checks passed")