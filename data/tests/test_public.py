import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import pandas as pd
from optimizer import optimize


def test_optimize():

    data = {
        "trade_id": [1, 2],
        "pnl": [10, -5],
        "mae": [2, 6],
        "mfe": [15, 3],
    }

    df = pd.DataFrame(data)

    result = optimize(df, [5], [10])

    assert len(result) == 1