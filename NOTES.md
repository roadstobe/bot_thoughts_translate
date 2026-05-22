# Session Notes

## Що зробили

- Визначили мету проекту: Telegram бот, куди вводиш текст українською, а Claude пояснює як це звучить природньо англійською (переклад + чому так кажуть + що не кажуть)
- Розібрали ключові концепції: `async/await`, pydantic `BaseSettings`, aiogram Router pattern, Claude API з prompt caching
- Вивчили документацію aiogram: Особливості, Приклад використання, Використання без диспетчера
- Визначили структуру проекту

## Структура проекту (запланована)

```
english-buddy-bot/
├── main.py              # точка входу — asyncio.run(main())
├── config.py            # pydantic Settings, читає .env
├── services/
│   └── claude.py        # async Claude API з prompt caching
├── bot/
│   ├── router.py        # aiogram Router
│   └── handlers.py      # обробники повідомлень
└── .env                 # TELEGRAM_BOT_TOKEN + ANTHROPIC_API_KEY
```

## Де зупинились

Концепції пояснені, код ще не написаний. Проект — порожній skeleton (`main.py` з `print("Hello")`).

## Які файли чіпали

- `main.py` — тільки читали, не змінювали
- `pyproject.toml` — читали (залежності вже додані: aiogram, anthropic, pydantic, python-dotenv)

## Наступні кроки

1. Створити `.env` з токенами (`TELEGRAM_BOT_TOKEN`, `ANTHROPIC_API_KEY`)
2. Написати `config.py` — pydantic `BaseSettings`
3. Написати `services/claude.py` — async виклик Claude з prompt caching
4. Написати `bot/handlers.py` — aiogram хендлер що приймає текст і повертає відповідь Claude
5. Переписати `main.py` — async main з polling

## Відкриті питання

- Який формат відповіді від Claude? (тільки переклад? чи блоки: переклад / пояснення / що не кажуть)
- Чи потрібні команди боту (`/start`, `/help`) чи тільки вільний текст?
- Чи зберігати історію розмови (context між повідомленнями) чи кожне повідомлення незалежне?
