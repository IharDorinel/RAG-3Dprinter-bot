import json
import uuid
import re
from tqdm import tqdm

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

def clean_text(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r" {2,}", " ", text)
    return text.strip()

def split_into_chunks(text):
    text = clean_text(text)
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks

if __name__ == "__main__":
    with open("data/processed/3dtoday_wiki_content_filled.json", "r", encoding="utf-8") as f:
        pages = json.load(f)

    output = []
    for page in tqdm(pages, desc="Нарезка страниц"):
        if not page["content"]:
            continue
        chunks = split_into_chunks(page["content"])
        for i, chunk in enumerate(chunks):
            output.append({
                "id": str(uuid.uuid4()),
                "title": page["title"],
                "topic": page["topic"],
                "section": page["section"],
                "source_url": page["url"],
                "chunk_index": i,
                "content_chunk": chunk
            })

    with open("data/processed/3dtoday_chunks.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"✅ Создано чанков: {len(output)}")
