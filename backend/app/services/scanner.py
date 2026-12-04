from app.schemas import ScanRow, ScannerResponse

DISCLAIMER = (
    "DEMO fixtures only. These values are illustrative, not live market data, "
    "investment advice, forecasts, or buy/sell recommendations."
)


def get_demo_scan() -> ScannerResponse:
    rows = [
        ScanRow(
            symbol="DEMO1", name="Illustrative Company A", asset_type="STOCK",
            price=100.0, momentum_score=82, quality_score=76, growth_score=71,
            valuation_score=64, risk_score=78, trend_score=100, quant_score=77.1,
            score_coverage=1.0, data_status="DEMO",
        ),
        ScanRow(
            symbol="DEMO2", name="Illustrative Company B", asset_type="STOCK",
            price=50.0, momentum_score=68, quality_score=84, growth_score=60,
            valuation_score=72, risk_score=86, trend_score=100, quant_score=75.0,
            score_coverage=1.0, data_status="DEMO",
        ),
        ScanRow(
            symbol="DEMOETF", name="Illustrative Broad Market ETF", asset_type="ETF",
            price=200.0, momentum_score=74, quality_score=None, growth_score=None,
            valuation_score=None, risk_score=90, trend_score=100, quant_score=82.0,
            score_coverage=1.0, data_status="DEMO",
        ),
    ]
    return ScannerResponse(dataset_status="DEMO", disclaimer=DISCLAIMER, rows=rows)
