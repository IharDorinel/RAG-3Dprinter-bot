from retrieval.faiss_search import faiss_search
from embeddings.embedder import get_embedder
from agents.dialog_agent import dialog_agent
from agents.expert_agent import expert_agent
from llm.gemini_client import safe_generate_content
from config import DEFAULT_MODEL_FAST, DEFAULT_MODEL_SMART

embedder = get_embedder()
index = None  # загрузи FAISS в main

async def answer_with_two_agents(query, chunks, user_context=""):
    # 1. Диалоговый агент уточняет
    dialog_response = await dialog_agent(query)
    user_context += "\n" + dialog_response.get("dialog", "")

    # 2. Эксперт ищет по базе
    found_chunks = faiss_search(query, chunks, index, embedder)
    answer = await expert_agent(query, user_context, found_chunks)
    
    return answer