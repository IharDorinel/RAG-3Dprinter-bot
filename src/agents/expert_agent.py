from llm.gemini_client import safe_generate_content
from agents.prompts import EXPERT_AGENT_PROMPT
from config import DEFAULT_MODEL_SMART

async def expert_agent(query, user_context, docs) -> str:
    context = "\n\n".join([d["content_chunk"][:800] for d in docs])
    prompt = f"{EXPERT_AGENT_PROMPT}\nКонтекст:\n{context}\nОтвет на: {query}\nУточнения пользователя: {user_context}"
    answer = await safe_generate_content(prompt, model_name=DEFAULT_MODEL_SMART)
    return answer