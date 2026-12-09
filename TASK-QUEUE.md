# Task queue

The live queue is `lab.db` (SQLite). Run `python3 -I lab/pipeline.py` to rebuild it with test data.

Schema covers the required fields (ID, title, agent, description, priority, dependencies, status, dates, output, test outcome, error code, retry count, authorization status, usage cost, next action) plus lock owner, lock expiry, timeout and dedupe key. All 11 statuses are defined in `lab/taskqueue.py`.

Open work: AUTH-1 to AUTH-9 (see AUTHORIZATION-QUEUE.md), licensing review, GitHub tests after AUTH-1.
