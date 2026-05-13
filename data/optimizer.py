import pandas as pd
import numpy as np


def calculate_sharpe(pnl_series):

    if len(pnl_series) == 0:
        return 0.0

    mean_return = pnl_series.mean()
    std_return = pnl_series.std(ddof=0)

    if std_return == 0:
        return 0.0

    return mean_return / std_return


def optimize(trades_df, stop_losses, take_profits, top_n=5):

    results = []

    if trades_df.empty:
        return []

    for sl in stop_losses:
        for tp in take_profits:

            adjusted_pnls = []
            stopped_out = 0
            took_profit = 0

            for _, trade in trades_df.iterrows():

                pnl = trade["pnl"]
                mae = trade["mae"]
                mfe = trade["mfe"]

                if mae >= sl:
                    adjusted_pnl = -sl
                    stopped_out += 1

                elif mfe >= tp:
                    adjusted_pnl = tp
                    took_profit += 1

                else:
                    adjusted_pnl = pnl

                adjusted_pnls.append(adjusted_pnl)

            pnl_series = pd.Series(adjusted_pnls)

            sharpe = calculate_sharpe(pnl_series)

            result = {
                "stop_loss": sl,
                "take_profit": tp,
                "sharpe": sharpe,
                "total_pnl": pnl_series.sum(),
                "stopped_out": stopped_out,
                "took_profit": took_profit,
            }

            results.append(result)

    results.sort(
        key=lambda x: (-x["sharpe"], -x["total_pnl"])
    )

    return results[:top_n]