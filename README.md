# LegacyFlow-Integration-Lab

Isolated technical validation for LegacyFlow AI. Synthetic data only. Budget $0. No production systems touched.

Layout: `lab/` (taskqueue.py, pipeline.py), `lab.db` (SQLite task store), `reports/status.html`, operational .md files.
Rebuild test data: `python3 -I lab/pipeline.py`.

Status: local queue validated. External integrations are blocked on authorization (see AUTHORIZATION-QUEUE.md).
