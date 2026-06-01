from anthropic import AsyncAnthropic

from bot.config import settings

_client = AsyncAnthropic(api_key=settings.anthropic_api_key)

SYSTEM_PROMPT = """You are an English language tutor for a Ukrainian speaker.
  The user writes in Ukrainian. Your job:
  1. Translate their message to natural, idiomatic English (not literal).
  2. Explain WHY native speakers phrase it that way — register, common collocations, alternatives.
  3. Give 1–2 example sentences using the same phrase in different contexts.
  Keep responses concise and use Telegram HTML formatting (<b>, <i>, <code>)."""


async def translate(text: str) -> str:
    try:
        response = await _client.messages.create(
            model="claude-opus-4-7",
            max_tokens=2048,
            thinking={"type": "adaptive"},
            system=[{
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }],
            messages=[{"role": "user", "content": text}],
        )

        return next(b.text for b in response.content if b.type == "text")
    except Exception as e:
        print(e)
        return "You're too poor."



