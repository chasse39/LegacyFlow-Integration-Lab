# Test plan

Order: 1) local queue (done), 2) GitHub after AUTH-1, 3) Supabase after AUTH-3, 4) n8n after AUTH-2, 5) AI providers after AUTH-4 and AUTH-5, 6) Gmail, Calendar, GrowthHub365, Stripe test mode, Vercel.

Scope and pass criteria follow section 9 of the master prompt. The section 10 pipeline reruns against real services as each one unlocks, replacing the STUB steps.
