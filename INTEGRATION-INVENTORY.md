# Integration inventory (checked 2026-12-09)

| Service | Availability | Status | Test | Next action |
|---|---|---|---|---|
| Claude Code | CLI 2.1.340 in cloud container | Connected | Test passed (CLI runs) | Link a repo for agent definitions |
| Git | 2.43.0 | Connected | Test passed | none |
| GitHub | gh signed in as chasse39, 4 repos attached | Connected | Not tested (no writes) | AUTH-1 |
| Node.js | v22.23.5 | Connected | Test passed | none |
| Python | 3.13, SQLite 3.53 | Connected | Test passed (pipeline) | none |
| n8n Cloud / API / MCP | Connector reconnected at account level, but its tools are not loaded in this session (checked 2026-12-09 17:50 UTC) | Configuration required | Not tested | Start a fresh thread so n8n tools load (AUTH-2) |
| Supabase | No connector or credentials | Configuration required | Not tested | AUTH-3 |
| PostgreSQL | psql 16.15 client only | Configuration required | Not tested | Depends on AUTH-3 |
| Vercel | api.vercel.com unreachable, no token | Unsupported from this container | Not tested | AUTH-4 |
| OpenAI API | api.openai.com unreachable, no key | Unsupported from this container | Not tested | AUTH-4, AUTH-5 |
| Anthropic API | Host reachable, no key | Configuration required | Not tested | AUTH-5 |
| Google Gemini API | Host reachable, no key | Configuration required | Not tested | AUTH-5 |
| Gmail | Connector sign-in expired | Authentication required | Not tested | AUTH-2 |
| Google Calendar | Connector active, 3 calendars listed | Connected (read only) | Test passed (read) | AUTH-6 for write tests |
| GrowthHub365 | No connector or credentials | Configuration required | Not tested | AUTH-7 |
| Stripe test mode | api.stripe.com unreachable, no key | Unsupported from this container | Not tested | AUTH-4, AUTH-8 |
| Google Drive / Docs | Connector active | Connected | Not tested | optional |
| Dropbox | Connector active | Connected | Test passed (identity read) | none |
| Notion | Workspace payment failure | Permission restricted | Test failed | Billing owned by Joseph, not needed for lab |
| Docker | CLI only, no daemon | Unsupported from this container | Test failed | AUTH-9 |
| Local SQLite queue | Built in this lab | Connected | Test passed | Migrate to Supabase later |

Other connected tools (Canva, Gamma, Supermetrics, Blotato, Lovable, HeyGen) are out of scope and untouched. Blotato and Canva can publish externally.
