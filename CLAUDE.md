# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

English Buddy Bot is a Telegram bot powered by Claude AI for English language learning tasks (translation, grammar checking, etc.).

## Tech Stack

- **Python 3.14+** with async/await patterns throughout
- **aiogram 3.x** — Telegram bot framework (async)
- **anthropic SDK** — Claude API integration
- **pydantic** — Data validation and settings management
- **python-dotenv** — Environment variable loading from `.env`
- **uv** — Package manager (use `uv` instead of `pip`)

## Commands

```bash
# Install dependencies
uv sync

# Run the bot
uv run python main.py
# or
python main.py

# Add a dependency
uv add <package>
```

## Architecture

The bot follows an async event-driven architecture:

1. **aiogram** handles the Telegram webhook/polling loop and routes incoming messages to handler functions
2. **Handler functions** call the Claude API via the anthropic SDK to process English language tasks
3. **Responses** are sent back to users through aiogram's Telegram API client

### Environment Variables

The bot requires these environment variables (typically in a `.env` file):
- `TELEGRAM_BOT_TOKEN` — Bot token from @BotFather
- `ANTHROPIC_API_KEY` — Claude API key from console.anthropic.com

### aiogram Patterns

- Routers (`Router()`) group related handlers; register them on the main `Dispatcher`
- Use `@router.message(...)` decorators with filters to handle specific message types
- Bot startup runs via `dp.start_polling(bot)` in an `asyncio.run()` entrypoint

### Claude API Patterns

- Use `async with anthropic.AsyncAnthropic() as client:` for async usage
- Enable prompt caching on system prompts with `cache_control={"type": "ephemeral"}` to reduce costs
