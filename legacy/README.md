# Preserved v1 scanner baseline

`quant_engine_v1.py` retains the original v1 scanner workflow and scoring weights from the supplied archive. It is a reference implementation for auditability and comparison, not the production scoring path.

Known limitations intentionally retained in this baseline:
- `avg_dollar_volume_20d` averages adjusted close rather than close multiplied by volume.
- Missing factor values can propagate through weighted composites; v1 does not provide explicit factor coverage or robust missing-data renormalization.
- Yahoo Finance data is best-effort, not a production licensed feed.
- The universe is user-supplied and is not a verified complete U.S. security master.

The newer `backend/quant/` modules address factor coverage and calculate dollar volume from close × volume when volume is available. The new models are still research hypotheses and require validation.
