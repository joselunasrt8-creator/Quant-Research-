from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    timestamp: datetime
    mode: Literal["research_only"]


class ScanRow(BaseModel):
    symbol: str
    name: str
    asset_type: Literal["STOCK", "ETF"]
    price: float | None = None
    momentum_score: float | None = None
    quality_score: float | None = None
    growth_score: float | None = None
    valuation_score: float | None = None
    risk_score: float | None = None
    trend_score: float | None = None
    quant_score: float | None = None
    score_coverage: float = Field(ge=0, le=1)
    data_status: Literal["DEMO", "LIVE", "STALE", "UNAVAILABLE"]
    as_of: datetime | None = None


class ScannerResponse(BaseModel):
    dataset_status: Literal["DEMO"]
    disclaimer: str
    rows: list[ScanRow]
