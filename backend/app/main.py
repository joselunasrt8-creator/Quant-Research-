from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import HealthResponse, ScannerResponse
from app.services.scanner import get_demo_scan

app = FastAPI(
    title="MindShift Quant API",
    version="0.1.0",
    description=(
        "Research-only stock and ETF analytics. No brokerage connectivity, "
        "order execution, or buy/sell instructions."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/api/health", response_model=HealthResponse, tags=["system"])
def health():
    return HealthResponse(
        status="ok",
        service="mindshift-quant-api",
        timestamp=datetime.now(timezone.utc),
        mode="research_only",
    )


@app.get("/api/scanner/demo", response_model=ScannerResponse, tags=["research"])
def demo_scanner():
    """Return explicitly labelled fixture rows; no live market data is implied."""
    return get_demo_scan()
