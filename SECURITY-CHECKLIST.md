# Security checklist

- [x] No credentials in lab files
- [x] Synthetic data only
- [x] No exposed command-execution interface
- [ ] Database isolation and row-level security (needs Supabase)
- [ ] Webhook authentication (needs n8n)
- [ ] API keys held only in environment secrets
- Blotato and Canva connectors can publish publicly and are unused by the lab.
- Expired Gmail and n8n sign-ins and the Notion payment failure are account issues, not lab defects.
