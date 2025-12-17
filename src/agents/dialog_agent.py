from llm.gemini_client import safe_generate_content
from agents.prompts import DIALOG_AGENT_PROMPT
from config import DEFAULT_MODEL_FAST

async def dialog_agent(query: str) -> dict:
    prompt = f"{DIALOG_AGENT_PROMPT}\nВопрос пользователя: {query}"
    response = await safe_generate_content(prompt, model_name=DEFAULT_MODEL_FAST)
    return {"dialog": response}