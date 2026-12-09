# Agent roster

Honest status: these agents are role definitions run by one Claude session plus the local queue. They are not yet independent processes.

| Agent | Role | Execution today | Needed for independence |
|---|---|---|---|
| Atlas | Coordinator | session + queue | scheduled worker |
| Marcus | Software engineer | session | repo (AUTH-1) |
| Nexus | Integration engineer | queue stub | n8n (AUTH-2) |
| Sentinel | Security | queue check | Supabase for RLS (AUTH-3) |
| Nova | AI integration | not started | keys and network (AUTH-4, AUTH-5) |
| Vera | QA | queue check | none |
| Ledger | Cost and licensing | queue stub | none |
| Scribe | Documentation | manual | none |
