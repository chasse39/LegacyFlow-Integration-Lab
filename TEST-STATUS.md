# Test status

Local tests passed: 5. Failed: 0. The AI step is a local STUB.

| Test | Result | Detail |
|---|---|---|
| Pipeline normal run (6 agent tasks, local stubs) | PASS | Tasks claimed in dependency order |
| Duplicate prevention | PASS | Identical assignment rejected by dedupe key |
| Simulated failure and retry | PASS | Transient failure retried once |
| Interrupted assignment recovery | PASS | Dead worker's lock expired, task re-queued |
| Lock expiry and timeout | PASS | One stale lock reaped |

External checks: Google Calendar read PASS, Dropbox identity PASS, Notion FAIL (workspace payment restricted), Docker FAIL (no daemon). Every other section 9 test is NOT TESTED because it is blocked on AUTHORIZATION-QUEUE.md.
