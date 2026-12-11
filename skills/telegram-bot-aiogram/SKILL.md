---
name: telegram-bot-aiogram
description: Production Telegram bot scaffold in Python with aiogram 3 — modular routers, typed callback_data (within the 64-byte UTF-8 limit), safe HTML formatting, FSM states, webhook/polling toggle, graceful shutdown and Docker setup. Use when building, structuring or auditing a Telegram bot in Python / aiogram 3 or «каркас Telegram-бота на aiogram».
---

# telegram-bot-aiogram

Most Telegram bots start as one 600-line `bot.py` and collapse the moment payments, admin flows or a second developer arrive. Your job is to scaffold or refactor an `aiogram 3` bot with clean separation of routers, handlers, services, keyboards and config — enforcing Telegram Bot API limits before deployment.

## 1. Layout and config

Organize the bot into small, testable modules:

- `bot/config.py` — typed settings (`pydantic-settings` or `@dataclass` from env: `BOT_TOKEN`, `ADMIN_IDS`, `WEBHOOK_URL`, `WEBHOOK_SECRET`, `DATABASE_URL`). Fail fast on missing `BOT_TOKEN`.
- `bot/keyboards/` — pure builders using `InlineKeyboardBuilder` and `CallbackData` subclasses (`prefix="book"`). Never pack raw strings or JSON into `callback_data`: Telegram rejects anything over **64 UTF-8 bytes** with `BUTTON_DATA_INVALID`.
- `bot/handlers/` — thin `Router` modules per feature (`start.py`, `booking.py`, `admin.py`, `fallback.py`). Register routers in a single `include_routers(...)` order with fallback last.
- `bot/services/` — database, payments, external APIs (zero `aiogram` imports here so business logic can be unit-tested).
- `bot/middlewares/` — throttling, DB session injection, structured error logging.

Full folder structure and starter snippets: [references/architecture.md](references/architecture.md).

## 2. Formatting and API hygiene

- Prefer `DefaultBotProperties(parse_mode=ParseMode.HTML)` over `MarkdownV2` unless the user specifically asks for MarkdownV2. Escape **every** user-supplied string with `html.escape(value)` before interpolating into HTML messages.
- Always call `await callback.answer()` on every callback query handler — otherwise Telegram keeps showing a spinner on the user's button for 30 seconds.
- On `callback_data`, store short IDs (`ord:4821`), never user text or localized labels.
- For Web App (`Mini App`) buttons, verify the target URL uses `https://`.
- Answer `/start` idempotently (upsert user, reset stuck FSM state with `await state.clear()`).

## 3. Runtime: polling vs webhook

- Use long polling (`dp.start_polling(bot)`) for local dev and small single-process bots; switch to webhooks (`aiohttp` / FastAPI) when running behind nginx with HTTPS, always checking `X-Telegram-Bot-Api-Secret-Token`.
- Handle `SIGTERM` cleanly so in-flight updates finish and DB pools close.
- Ship a minimal multi-stage `Dockerfile` running as a non-root user and never baking `.env` into the image.

## 4. Verify

Before finishing:
1. Run `python3 -m compileall bot` (and `pytest` / `ruff` if present).
2. Confirm every `CallbackData.pack()` example stays ≤ 64 UTF-8 bytes.
3. Confirm no handler forgets `await callback.answer()` and no unescaped user input is interpolated into HTML/MarkdownV2.

Done when the bot passes syntax/type checks, respects Bot API limits, and starts cleanly with a valid `BOT_TOKEN`.
