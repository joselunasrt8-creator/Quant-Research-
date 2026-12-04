"""Price feature extraction. Dollar volume uses close multiplied by volume."""
from __future__ import annotations

import numpy as np
import pandas as pd


def calculate_price_features(history: pd.DataFrame) -> dict:
    if history is None or history.empty or "Close" not in history:
        return {}
    close = pd.to_numeric(history["Close"], errors="coerce").dropna()
    if len(close) < 260:
        return {}
    last = float(close.iloc[-1])
    if not np.isfinite(last) or last <= 0:
        return {}

    def ret(period: int):
        if len(close) <= period:
            return np.nan
        base = float(close.iloc[-period - 1])
        return last / base - 1 if base > 0 else np.nan

    daily_returns = close.pct_change().dropna()
    result = {
        "price": last,
        "return_3m": ret(63),
        "return_6m": ret(126),
        "return_12m": ret(252),
        "momentum_12_1": last / float(close.iloc[-22]) - 1,
        "volatility_1y": float(daily_returns.tail(252).std() * np.sqrt(252)),
        "above_200dma": bool(last > close.tail(200).mean()),
    }
    if "Volume" in history:
        aligned = pd.DataFrame({
            "close": pd.to_numeric(history["Close"], errors="coerce"),
            "volume": pd.to_numeric(history["Volume"], errors="coerce"),
        }).dropna().tail(20)
        result["avg_dollar_volume_20d"] = (
            float((aligned["close"] * aligned["volume"]).mean()) if not aligned.empty else np.nan
        )
    else:
        result["avg_dollar_volume_20d"] = np.nan
    return result
