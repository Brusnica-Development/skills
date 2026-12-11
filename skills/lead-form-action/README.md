# Lead form action (Next.js)

Builds a resilient lead-capture pipeline for Next.js App Router: a Server Action for your site form plus an optional CORS `POST /api/lead` endpoint for external landing pages — with honeypot anti-spam, per-IP and global rate limits, `zod` validation, durable `leads.jsonl` archiving outside the deploy directory before delivery, and Telegram + Resend fallback notifications.

## Use

Ask Claude, in your Next.js project:

- "Build a lead form Server Action that archives to JSONL and notifies Telegram with Resend fallback"
- "Add a CORS-locked POST /api/lead endpoint for our static landing pages"
- «Сделай надёжную форму заявок в Next.js с архивом и доставкой в Telegram»

## Needs

- A Next.js App Router codebase with `zod`.
- Optional env vars: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `RESEND_API_KEY`, `LEAD_EMAIL_TO`, `LEAD_LOG_PATH`.

## Limits

- In-memory rate limiting assumes a single Node process (VPS / PM2 / Docker). For multi-instance serverless hosting, swap the rate-limit Map for Redis or Upstash KV.
