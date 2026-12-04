# Data policy and research integrity

Every production observation must include provider, retrieval timestamp, market as-of timestamp, and quality status. The UI must distinguish DEMO, LIVE, STALE, and UNAVAILABLE.

The current dashboard endpoint serves only fixtures labelled DEMO. A future adapter may not label a dataset LIVE until provider coverage and freshness checks have passed. Yahoo Finance through yfinance is a development convenience, not a licensed institutional feed. Confirm provider terms and redistribution rights before any paid customer access.

Do not publish rankings without disclosing factor coverage, universe definition, model version, and data timestamp. Stock and ETF models are separate. Rankings are research outputs, not individualized recommendations or trade instructions.


## Evidence status and release gates

Every dataset, factor model, ranking, and strategy must carry an explicit evidence status. Use the following lifecycle:

1. `THEORETICAL` — hypothesis only.
2. `DATA_UNVERIFIED` — source, coverage, freshness, or quality not yet established.
3. `DATA_VALIDATED` — documented quality checks passed for the intended use.
4. `BACKTESTED` — historical test completed with assumptions, costs, slippage, and limitations disclosed.
5. `OUT_OF_SAMPLE_VALIDATED` — independent holdout and walk-forward validation completed.
6. `PAPER_TESTED` — forward simulation completed against live market data without real orders.
7. `PRODUCTION_APPROVED` — documented release criteria, operational controls, and independent review passed.

Do not promote a status based on an attractive result alone. Retain evidence artifacts, dataset version, provider, retrieval and market as-of timestamps, universe definition, model version, test period, assumptions, and reviewer sign-off. A backtest does not establish future profitability.

## Data validation checklist

- Provider identity, licensing, redistribution rights, and permitted use documented.
- Security identifiers and universe membership validated, including delisted securities where relevant.
- Timestamp, timezone, market calendar, and freshness checks passed.
- Missing, duplicated, anomalous, and stale observations measured and disclosed.
- Corporate actions and adjusted/unadjusted price treatment documented.
- Fundamentals use point-in-time availability to avoid look-ahead bias.
- Coverage and known survivorship limitations disclosed.
- Reproducible snapshots and data lineage retained.

## Strategy validation checklist

- Hypothesis and factor definitions written before testing.
- Training, validation, and holdout periods separated.
- Look-ahead, survivorship, and selection bias assessed.
- Transaction costs, spreads, slippage, liquidity, and capacity assumptions included.
- Benchmark and risk-adjusted comparisons included.
- Walk-forward and regime sensitivity tests completed.
- Results independently reproducible; weak or failed results retained, not discarded.

## Automation restriction

Trading automation remains disabled and out of scope until all required evidence gates are met. No brokerage connection, order routing, or real-money execution is allowed in the current research platform. Any future production approval requires a separate risk, security, operational, and legal/compliance review.
