# MindShift Quant

Research-only quantitative research platform for U.S.-listed stocks and ETFs.

## Product principles
- One data and research workflow with separate stock and ETF scoring models.
- Transparent factor definitions, score coverage, source provenance, and as-of timestamps.
- No brokerage connection, order routing, automated trading, or buy/sell instructions.
- Capital-preservation framework is kept separate from research rankings. Current Stage 1 policy: $0 stock purchases; research and reserve accumulation only.
- Demo data must always be labelled DEMO. Never represent mock data as live market data.

## Repository layout
- `backend/`: FastAPI service and quantitative research modules.
- `frontend/`: React + TypeScript dashboard.
- `legacy/`: preserved original Python scanner, unchanged for traceability.
- `tests/`: automated tests for scoring and API behavior.
- `docs/`: architecture, data contracts, roadmap, and limitations.

## Quick start (backend)
Python 3.11+ recommended.

```bash
cd backend
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API.

## Quick start (frontend)
```bash
cd frontend
npm install
npm run dev
```

Set `VITE_API_BASE_URL=http://127.0.0.1:8000` in `frontend/.env.local` when connecting the dashboard to the API.

## Scanner status
The original v1 scanner is preserved in `legacy/quant_engine_v1.py`. It is a prototype and has known limitations, including a dollar-volume field that currently averages adjusted close rather than close multiplied by volume, and composite scores that do not fully renormalize around missing factor data. Do not use those fields as validated liquidity metrics. The new research modules explicitly report factor coverage and use close × volume for dollar volume when volume is available.

## Data and validation limitations
The initial adapter is designed for development and may use Yahoo Finance via yfinance. It is not a licensed institutional feed and may be delayed, incomplete, rate-limited, or inconsistent. Production use requires a licensed data provider, a maintained security master, point-in-time fundamentals, corporate-action handling, and documented redistribution rights. No performance claim is made until reproducible out-of-sample testing has been completed.

## Current implementation status
This repository is an initial application foundation. Market data provider integrations, full-universe security master, authentication, production database, institutional filings, ETF flows, and backtesting are not yet production-ready.


## Evidence-first release policy

All models, signals, strategies, and future automation are theoretical until their inputs and outputs have been validated. A score or historical backtest is not proof of an investable edge or future profitability.

Every research module and strategy must expose one of these evidence states:
- `THEORETICAL`: hypothesis or proposed model; not validated.
- `DATA_UNVERIFIED`: source, coverage, freshness, or quality has not passed checks.
- `DATA_VALIDATED`: data passed documented quality checks for the stated use.
- `BACKTESTED`: historical test completed with assumptions and limitations disclosed.
- `OUT_OF_SAMPLE_VALIDATED`: independent out-of-sample and walk-forward checks completed.
- `PAPER_TESTED`: forward simulation completed against live market data without real orders.
- `PRODUCTION_APPROVED`: documented release criteria and independent review passed.

Evidence states are not interchangeable. A module must not claim a later state without recorded test artifacts, dates, data versions, model versions, and review. No performance or predictive-accuracy claims without reproducible evidence.

## Automation boundary

A trading bot is explicitly out of scope for the current product phase. No brokerage connection, order entry, execution, or automated trading is permitted. Any future proposal requires a separate approval process after data validation, robust backtesting, out-of-sample validation, paper testing, operational risk controls, and legal/compliance review.

## Current capital-preservation policy

MindShift Stage 1 remains controlling: $0 stock purchases; research and reserve accumulation only. Research rankings must never override or modify this policy.
