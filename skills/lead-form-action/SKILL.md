---
name: lead-form-action
description: Reliable lead-capture pipeline for Next.js App Router — Server Action and optional CORS POST /api/lead sharing one pipeline: honeypot spam trap, per-IP + global rate limit, zod validation, durable JSONL archive written BEFORE delivery, Telegram Bot notification and Resend email fallback with timeouts. Use when building contact forms or lead endpoints in Next.js or «форма заявок с доставкой в Telegram».
---

# lead-form-action

Contact forms fail silently in two ways: a third-party API (Telegram, Resend, Slack) times out and the lead disappears forever, or a spam bot floods your chat by spoofing `X-Forwarded-For`. Your job is to wire a single durable lead pipeline where **every valid submission is archived to disk before notification is attempted**, and the visitor sees success only if the lead was either stored or delivered.

## 1. Shared pipeline (`src/lib/leads.ts`)

Keep form validation, rate limiting, archiving and delivery in one module used by both the Server Action (`src/app/actions/lead.ts`) and any public CORS endpoint (`src/app/api/lead/route.ts`).

1. **Honeypot:** hidden field `company` (off-screen, `tabIndex={-1}`, `autoComplete="off"`). If non-empty, return fake `{ status: "success" }` / `{ ok: true }` without storing or notifying.
2. **Rate limit:** enforce **both** a per-IP window (e.g. 5 / 10 min) and a **global cap** (e.g. 30 / 10 min) plus a max key count so memory cannot grow unbounded. Per-IP keys from headers can be spoofed; the global cap is the real backstop. Note in comments: swap to Redis/KV on serverless multi-instance deployments.
3. **Validation:** strict `zod` schema with trimmed lengths (`name`, `contact`, `message`, optional `budget`, `source`, `locale`).
4. **Archive first:** append one JSON line (`{ receivedAt, ...lead }\n`) to `LEAD_LOG_PATH` (defaulting **outside** the deployed app directory, e.g. `../data/leads.jsonl`, so `rsync --delete` and redeploys never wipe it).
5. **Delivery with fallback:** try Telegram (`sendMessage` with `parse_mode: "HTML"`, escaping `&`, `<`, `>` on every field) with `AbortSignal.timeout(10_000)`. If Telegram is unconfigured or fails, try Resend email fallback. Return `archived || notified`.

Full reference implementation and security checks: [references/pipeline.md](references/pipeline.md).

## 2. Optional cross-origin endpoint (`POST /api/lead`)

When static landing pages on other domains submit into the same backend:

- Restrict `Origin` strictly against an explicit allowlist (`LEAD_CORS_ORIGINS`, comma-separated). Reject unknown or missing `Origin` with `403` and no `Access-Control-Allow-Origin` header.
- Set `Vary: Origin` on every response (including `OPTIONS` `204` and errors).
- Reuse the exact same rate limit, honeypot check and `acceptLead()` pipeline.

## 3. Verify

Build and start locally, then verify:
1. Empty / invalid payload returns field errors (`400` on `/api/lead`) and writes nothing to `leads.jsonl`.
2. Payload with non-empty `company` honeypot returns success and writes nothing to `leads.jsonl`.
3. Valid submission without Telegram tokens writes a valid JSON line to `leads.jsonl` and returns success.
4. `OPTIONS /api/lead` with an allowed `Origin` returns `204` + CORS headers; an unknown `Origin` returns `403`.
5. Sending 6 requests from the same IP hits the rate limit (`429` / error).

Done when all five checks pass and no secrets are logged or committed.
