"""
MindShift Quant Research Engine — Version 1 (preserved baseline)
Research and paper-trading only. No order execution.

This is the original v1 scoring workflow retained for comparison. It intentionally
preserves its original scoring behavior and known limitations; see README.
"""
from __future__ import annotations
import argparse
import logging
import math
import time
from pathlib import Path
import numpy as np
import pandas as pd
import yfinance as yf

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


def safe_float(value):
    try:
        x = float(value)
        return x if math.isfinite(x) else np.nan
    except (TypeError, ValueError):
        return np.nan


def percentile_score(series: pd.Series, higher_is_better=True) -> pd.Series:
    s = series.copy()
    if not higher_is_better:
        s = -s
    valid = s.dropna()
    out = pd.Series(np.nan, index=s.index, dtype=float)
    if len(valid):
        out.loc[valid.index] = valid.rank(pct=True) * 100
    return out


def download_prices(symbols, period="2y"):
    return yf.download(tickers=symbols, period=period, interval="1d",
        auto_adjust=True, group_by="ticker", threads=True, progress=False)


def get_close_frame(raw, symbols):
    if raw is None or raw.empty:
        return pd.DataFrame()
    if isinstance(raw.columns, pd.MultiIndex):
        frames = {}
        for symbol in symbols:
            try:
                frames[symbol] = raw[symbol]["Close"]
            except (KeyError, TypeError):
                continue
        return pd.DataFrame(frames)
    if "Close" in raw.columns and len(symbols) == 1:
        return pd.DataFrame({symbols[0]: raw["Close"]})
    return pd.DataFrame()


def price_features(close: pd.Series):
    s = close.dropna()
    if len(s) < 260:
        return {}
    last = safe_float(s.iloc[-1])
    if not np.isfinite(last) or last <= 0:
        return {}
    def ret(n):
        return safe_float(last / s.iloc[-n-1] - 1) if len(s) > n else np.nan
    daily = s.pct_change().dropna()
    return {
        "price": last, "return_3m": ret(63), "return_6m": ret(126),
        "return_12m": ret(252),
        "momentum_12_1": safe_float(last / s.iloc[-22] - 1) if len(s) >= 252 else np.nan,
        "volatility_1y": safe_float(daily.tail(252).std() * np.sqrt(252)),
        # Preserved v1 defect: this is mean adjusted close, not dollar volume.
        "avg_dollar_volume_20d": safe_float(s.tail(20).mean()),
        "above_200dma": bool(last > s.tail(200).mean()),
    }


def fetch_fundamentals(symbol):
    try:
        info = yf.Ticker(symbol).info or {}
    except Exception as exc:
        logging.debug("Fundamental lookup failed for %s: %s", symbol, exc)
        return {}
    fields = {
        "market_cap":"marketCap", "trailing_pe":"trailingPE", "forward_pe":"forwardPE",
        "price_to_sales":"priceToSalesTrailing12Months", "return_on_equity":"returnOnEquity",
        "profit_margin":"profitMargins", "revenue_growth":"revenueGrowth",
        "earnings_growth":"earningsGrowth", "debt_to_equity":"debtToEquity",
        "free_cashflow":"freeCashflow",
    }
    return {name: safe_float(info.get(key)) for name, key in fields.items()}


def add_scores(df):
    df = df.copy()
    df["momentum_score"] = (
        percentile_score(df["momentum_12_1"]) * .50
        + percentile_score(df["return_6m"]) * .30
        + percentile_score(df["return_3m"]) * .20
    )
    df["risk_score"] = percentile_score(df["volatility_1y"], higher_is_better=False)
    df["trend_score"] = df["above_200dma"].astype(float) * 100
    stocks, etfs = df["asset_type"].eq("STOCK"), df["asset_type"].eq("ETF")
    for col, higher in [
        ("return_on_equity", True), ("profit_margin", True), ("revenue_growth", True),
        ("earnings_growth", True), ("free_cashflow", True), ("debt_to_equity", False),
        ("forward_pe", False),
    ]:
        df.loc[stocks, f"{col}_score"] = percentile_score(df.loc[stocks, col], higher)
    df["quality_score"] = (
        df["return_on_equity_score"]*.30 + df["profit_margin_score"]*.25
        + df["free_cashflow_score"]*.20 + df["debt_to_equity_score"]*.15
        + df["earnings_growth_score"]*.10
    )
    df["growth_score"] = df["revenue_growth_score"]*.50 + df["earnings_growth_score"]*.50
    df["valuation_score"] = df["forward_pe_score"]
    df.loc[etfs, "quality_score"] = df.loc[etfs, "risk_score"]
    df.loc[etfs, "growth_score"] = df.loc[etfs, "momentum_score"]
    df.loc[etfs, "valuation_score"] = np.nan
    df["quant_score"] = np.nan
    df.loc[stocks, "quant_score"] = (
        df.loc[stocks,"momentum_score"]*.25 + df.loc[stocks,"quality_score"]*.25
        + df.loc[stocks,"growth_score"]*.15 + df.loc[stocks,"valuation_score"]*.15
        + df.loc[stocks,"risk_score"]*.10 + df.loc[stocks,"trend_score"]*.10
    )
    df.loc[etfs, "quant_score"] = (
        df.loc[etfs,"momentum_score"]*.45 + df.loc[etfs,"risk_score"]*.30
        + df.loc[etfs,"trend_score"]*.25
    )
    df["within_type_rank"] = df.groupby("asset_type")["quant_score"].rank(
        ascending=False, method="min")
    return df


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="universe.csv")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--sleep", type=float, default=.15)
    args = parser.parse_args()
    input_path = ROOT / args.input
    if not input_path.exists():
        raise SystemExit(f"Missing {input_path}. Copy universe_template.csv to universe.csv.")
    universe = pd.read_csv(input_path)
    if not {"symbol", "asset_type"}.issubset(universe.columns):
        raise SystemExit("Input must contain symbol and asset_type columns.")
    universe["symbol"] = universe["symbol"].astype(str).str.strip().str.upper()
    universe["asset_type"] = universe["asset_type"].astype(str).str.strip().str.upper()
    universe = universe[universe.symbol.ne("") & universe.asset_type.isin(["STOCK","ETF"])]
    universe = universe.drop_duplicates("symbol")
    if args.limit:
        universe = universe.head(args.limit)
    if universe.empty:
        raise SystemExit("No valid STOCK or ETF symbols found.")
    symbols = universe.symbol.tolist()
    logging.info("Downloading price history for %d securities", len(symbols))
    close = get_close_frame(download_prices(symbols), symbols)
    records = []
    for row in universe.itertuples(index=False):
        record = {"symbol":row.symbol, "asset_type":row.asset_type}
        if row.symbol in close.columns:
            record.update(price_features(close[row.symbol]))
        if row.asset_type == "STOCK":
            record.update(fetch_fundamentals(row.symbol))
            time.sleep(max(0, args.sleep))
        records.append(record)
    results = pd.DataFrame(records)
    if "price" not in results:
        raise SystemExit("No usable price data returned.")
    results = results.dropna(subset=["price"])
    if results.empty:
        raise SystemExit("No securities had enough usable price history.")
    results = add_scores(results)
    results["quant_score"] = results.quant_score.round(2)
    results = results.sort_values(["asset_type","quant_score"], ascending=[True,False])
    out = OUTPUT_DIR / "quant_rankings.csv"
    results.to_csv(out, index=False)
    summary = (
        f"Run completed: {pd.Timestamp.now(tz='UTC').isoformat()}\n"
        f"Input securities: {len(universe)}\nScored securities: {len(results)}\n"
        f"Stocks scored: {(results.asset_type == 'STOCK').sum()}\n"
        f"ETFs scored: {(results.asset_type == 'ETF').sum()}\n"
        "Scores are research rankings, not forecasts or buy/sell instructions.\n"
        "Fundamental fields may be missing, stale, or inconsistent.\n"
    )
    (OUTPUT_DIR / "run_summary.txt").write_text(summary, encoding="utf-8")
    print(summary)
    print(f"Saved rankings to: {out}")


if __name__ == "__main__":
    main()
