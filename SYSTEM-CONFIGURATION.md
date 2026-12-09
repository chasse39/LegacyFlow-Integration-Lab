# System configuration

Container: Linux, Python 3.13, Node 22, Git 2.43, gh signed in, psql client, SQLite 3.53. Docker CLI has no daemon. Outbound HTTPS goes through an allowlist proxy.

## Execution mechanisms evaluated

| Mechanism | Status |
|---|---|
| Local queue and worker script | Built, works, session-bound |
| Claude Code project agents | Possible once a repo is linked |
| Claude Code programmatic mode | CLI present, untested |
| Agent SDK | Not installed, needs an API key (AUTH-5) |
| n8n workflows and authenticated webhooks | Blocked on AUTH-2 |
| GitHub Actions | Needs a repo (AUTH-1) |
| Scheduled tasks | Platform triggers exist, none created |
| Local computer workers | Needs AUTH-9 |

No command-execution endpoint is exposed. Workers run named functions only, with lock timeouts and retry limits.

Recommended path: SQLite now, then a Supabase queue with n8n webhook triggers and a scheduled worker once AUTH-2 and AUTH-3 are granted.
