# Authorization queue

No secrets in chat. Use connector sign-in or environment secrets.

| ID | Service | Action | Permission | How | Cost | Affects | Status |
|---|---|---|---|---|---|---|---|
| AUTH-1 | GitHub | Approve private repo LegacyFlow-Integration-Lab, or name an existing repo | repo create and push | Reply yes or name the repo | $0 | Marcus, Atlas | Open |
| AUTH-2 | n8n, Gmail | Reconnect both connectors, give n8n instance URL | OAuth sign-in | claude.ai Settings, Connectors | $0 | Nexus, Gmail tests | Open |
| AUTH-3 | Supabase | Name or approve a free-tier test project | test project owner | Connection string as environment secret | $0 on free tier | Queue, RLS tests | Open |
| AUTH-4 | Network | Allow api.openai.com, api.stripe.com, api.vercel.com | environment allowlist | Environment network settings | $0 | Nova, Stripe, Vercel | Open |
| AUTH-5 | AI providers | Add Anthropic, OpenAI, Gemini keys with a spend cap | key per provider | Environment secrets, cap near $1 | Pennies, needs approval | Nova | Open |
| AUTH-6 | Google Calendar | Confirm a dedicated test calendar | write on test calendar | Create calendar LegacyFlow-Test | $0 | Calendar tests | Open |
| AUTH-7 | GrowthHub365 | Sandbox access, synthetic leads only | API key | Environment secrets | Unknown | GHL tests | Open |
| AUTH-8 | Stripe | Test-mode key only | sk_test key | Environment secrets | $0 | Stripe tests | Open |
| AUTH-9 | Computer link | Optional, for Docker, Vercel CLI, scheduled workers | folder and Remote Control | Approve link card | $0 | Independent workers | Open |
