# Preserved v1 scanner

`quant_engine_v1.py` is the original scanner copied without modification from the supplied MindShift Quant Research Engine v1 archive. It is retained for auditability and comparison while newer modules are developed.

Known limitations documented during review:
- `avg_dollar_volume_20d` is calculated as mean adjusted close, not mean(close × volume).
- Missing factor values can propagate through weighted composites; v1 does not provide explicit factor coverage or robust missing-data renormalization.
- Yahoo Finance data is best-effort, not a production licensed feed.
- The universe is user-supplied and is not a verified complete U.S. security master.
