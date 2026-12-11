# aiogram 3 production layout & patterns

## Recommended directory tree

```text
bot/
├── __main__.py        # entrypoint: logging, Bot, Dispatcher, polling/webhook
├── config.py          # env validation (BOT_TOKEN, ADMIN_IDS, WEBHOOK_*)
├── handlers/
│   ├── __init__.py    # register_routers(dp)
│   ├── start.py       # /start, /help, state.clear()
│   ├── booking.py     # domain flow + FSM
│   └── admin.py       # filtered by AdminFilter
├── keyboards/
│   └── menu.py        # InlineKeyboardBuilder + CallbackData factories
├── middlewares/
│   └── throttle.py    # per-user rate limit
└── services/
    └── storage.py     # DB / HTTP calls (no aiogram imports)
```

## Typed CallbackData (safe under 64 bytes)

```python
from aiogram.filters.callback_data import CallbackData
from aiogram.utils.keyboard import InlineKeyboardBuilder

class SlotCallback(CallbackData, prefix="slot"):
    action: str  # "pick" | "cancel"
    slot_id: int

def slots_keyboard(slots: list[tuple[int, str]]):
    kb = InlineKeyboardBuilder()
    for slot_id, label in slots:
        kb.button(text=label, callback_data=SlotCallback(action="pick", slot_id=slot_id))
    kb.adjust(2)
    return kb.as_markup()
```

## Safe HTML formatting

```python
import html
from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

bot = Bot(
    token=settings.bot_token,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)

def welcome_text(first_name: str) -> str:
    return f"Hi, <b>{html.escape(first_name)}</b>! Pick an option below."
```

## Callback query checklist

- Every `@router.callback_query(...)` handler calls `await callback.answer()` (even on validation errors) so Telegram clears the loading indicator.
- Validate `len(packed.encode("utf-8")) <= 64` for every dynamic `callback_data`.
- Verify `X-Telegram-Bot-Api-Secret-Token` in webhook handlers when running behind nginx.
