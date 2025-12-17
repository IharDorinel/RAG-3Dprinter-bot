import json
from time import sleep
from tqdm import tqdm
from extract_content import extract_3dtoday_text
from categorizer import assign_category

def build_wiki_corpus(wiki_links):
    wiki_content = []

    for i, item in enumerate(tqdm(wiki_links, desc="Сбор контента Wiki")):
        text = extract_3dtoday_text(item["url"])
        category = assign_category(item["title"])
        wiki_content.append({
            "title": item["title"],
            "url": item["url"],
            "section": category,
            "topic": item["title"],
            "content": text
        })
        sleep(1)
    
    with open("data/processed/3dtoday_wiki_content_filled.json", "w", encoding="utf-8") as f:
        json.dump(wiki_content, f, ensure_ascii=False, indent=2)
    
    return wiki_content