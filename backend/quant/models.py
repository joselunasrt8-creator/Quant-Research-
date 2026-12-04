"""Separate stock and ETF models. Weights are research hypotheses, not validated alpha."""
from __future__ import annotations

import pandas as pd
from app.quant.factors import percentile_score, weighted_score

STOCK_WEIGHTS = {
    "momentum_score": 0.25,
    "quality_score": 0.25,
    "growth_score": 0.15,
    "valuation_score": 0.15,
    "risk_score": 0.10,
    "trend_score": 0.10,
}
ETF_WEIGHTS = {
    "momentum_score": 0.45,
    "risk_score": 0.30,
    "trend_score": 0.25,
}


def score_stock_factors(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()
    # Within-universe percentile transforms. Lower leverage and lower forward P/E
    # receive higher scores; negative/zero valuation cases need later policy review.
    mappings = {
        "momentum_12_1": True,
        "return_6m": True,
        "return_3m": True,
        "return_on_equity": True,
        "profit_margin": True,
        "free_cashflow": True,
        "debt_to_equity": False,
        "revenue_growth": True,
        "earnings_growth": True,
        "forward_pe": False,
        "volatility_1y": False,
    }
    for field, higher in mappings.items():
        if field in result:
            result[field + "_score"] = percentile_score(result[field], higher)

    momentum = weighted_score(result, {
        "momentum_12_1_score": .50, "return_6m_score": .30, "return_3m_score": .20
    })
    quality = weighted_score(result, {
        "return_on_equity_score": .30, "profit_margin_score": .25,
        "free_cashflow_score": .20, "debt_to_equity_score": .15,
        "earnings_growth_score": .10,
    })
    growth = weighted_score(result, {
        "revenue_growth_score": .50, "earnings_growth_score": .50
    })
    result["momentum_score"] = momentum.score
    result["momentum_coverage"] = momentum.coverage
    result["quality_score"] = quality.score
    result["quality_coverage"] = quality.coverage
    result["growth_score"] = growth.score
    result["growth_coverage"] = growth.coverage
    result["valuation_score"] = result.get("forward_pe_score")
    result["risk_score"] = result.get("volatility_1y_score")
    result["trend_score"] = pd.to_numeric(result.get("above_200dma"), errors="coerce") * 100
    composite = weighted_score(result, STOCK_WEIGHTS)
    result["quant_score"] = composite.score
    result["score_coverage"] = composite.coverage
    return result


def score_etf_factors(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()
    for field, higher in {
        "momentum_12_1": True, "return_6m": True, "return_3m": True,
        "volatility_1y": False,
    }.items():
        if field in result:
            result[field + "_score"] = percentile_score(result[field], higher)
    momentum = weighted_score(result, {
        "momentum_12_1_score": .50, "return_6m_score": .30, "return_3m_score": .20
    })
    result["momentum_score"] = momentum.score
    result["momentum_coverage"] = momentum.coverage
    result["risk_score"] = result.get("volatility_1y_score")
    result["trend_score"] = pd.to_numeric(result.get("above_200dma"), errors="coerce") * 100
    composite = weighted_score(result, ETF_WEIGHTS)
    result["quant_score"] = composite.score
    result["score_coverage"] = composite.coverage
    return result
