# MindShift Quant roadmap

## Governing principle

All models, signals, and strategies are theoretical until supported by verified data and reproducible testing. The platform is research-only. Trading automation is not part of the current scope.

## Phase 1 — Research foundation
- Maintain distinct stock and ETF models.
- Define a maintained, versioned research universe.
- Record provider, retrieval time, market as-of time, model version, universe, factor coverage, and quality status.
- Label fixtures and simulated values as DEMO.
- Add automated tests for calculations, missing-data behavior, API contracts, and data quality.

**Exit gate:** core calculations and API behavior pass automated tests; no fixture or unverified observation can be labelled LIVE.

## Phase 2 — Verified market data
- Select a provider with appropriate coverage, licensing, and redistribution terms.
- Validate identifiers, historical coverage, freshness, timestamps, corporate actions, and missing data.
- Add point-in-time fundamentals and delisted-security coverage where available.
- Persist reproducible data snapshots and lineage.

**Exit gate:** documented data-quality report and reproducible snapshot for each supported dataset. No unsupported claims of institutional-grade coverage.

## Phase 3 — Research model validation
- Freeze and document factor definitions and model versions.
- Report score coverage and missing-data treatment.
- Compare model outputs to simple baselines.
- Retain failed experiments and prevent silent model changes.

**Exit gate:** reproducible results with documented assumptions and limitations. Rankings remain research outputs, not trade instructions.

## Phase 4 — Backtesting and independent validation
- Build a point-in-time backtesting framework.
- Include transaction costs, spreads, slippage, liquidity, and capacity assumptions.
- Separate training, validation, and holdout periods.
- Test for look-ahead, survivorship, selection, and regime bias.
- Perform walk-forward and sensitivity analysis.

**Exit gate:** independent out-of-sample evidence, reproducible test artifacts, and documented review. Backtests do not prove future profitability.

## Phase 5 — Paper testing
- Run forward simulations against live market data without real orders.
- Log every signal, input snapshot, model version, timestamp, and hypothetical execution assumption.
- Compare simulated fills and costs with observed market conditions.
- Monitor drift, outages, stale data, and risk limits.

**Exit gate:** predeclared paper-testing criteria met over a meaningful period and independently reviewed.

## Phase 6 — Separate production approval review
This is a future decision, not an automatic consequence of passing earlier phases. Any proposed trading automation requires separate authorization, security and operational risk review, legal/compliance review, and documented controls. Brokerage integration and real-money execution remain disabled unless explicitly approved through that process.

## Evidence lifecycle

- `THEORETICAL`
- `DATA_UNVERIFIED`
- `DATA_VALIDATED`
- `BACKTESTED`
- `OUT_OF_SAMPLE_VALIDATED`
- `PAPER_TESTED`
- `PRODUCTION_APPROVED`

Statuses must be earned by recorded evidence; they must never be inferred from a model score or marketing claim.

## Capital-preservation constraint

MindShift Stage 1 remains unchanged: $0 stock purchases; research and reserve accumulation only. No research result or future automation may override this constraint.
