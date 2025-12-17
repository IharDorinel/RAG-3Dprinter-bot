from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

async def safe_generate_content(prompt, model_name):
    try:
        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"⚠️ Ошибка LLM: {e}")
        return "[Ответ недоступен]"