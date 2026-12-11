# Telegram bot (aiogram 3)

Scaffolds or refactors a production Python Telegram bot with `aiogram 3`: clean router structure, typed `CallbackData` within Telegram's 64-byte UTF-8 limit, safe HTML escaping, FSM state handling, polling/webhook setup and Docker packaging.

## Use

Ask Claude, in your project:

- "Scaffold a production Telegram bot with aiogram 3 for client bookings"
- "Refactor our single-file aiogram bot into routers, keyboards and services"
- «Собери каркас Telegram-бота на aiogram 3 с админкой и вебхуком»

## Needs

- Python 3.11+ and `aiogram` 3.x.
- A Telegram bot token from `@BotFather` when ready to run.

## Limits

- Does not provision hosting or TLS certificates; webhook mode requires an HTTPS domain pointing at your server.

Design inline button layouts and export ready `aiogram 3` code with the free [Telegram Inline Keyboard Builder](https://brusnica.dev/en/tools/telegram-inline-keyboard).
