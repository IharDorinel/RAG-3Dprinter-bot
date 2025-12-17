import requests
from bs4 import BeautifulSoup
import json
from time import sleep

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

def extract_3dtoday_text(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        content = soup.select_one("section.content div.post div.body div.content.wiki")
        if not content:
            return ""
        for tag in content(["script", "style", "aside", "nav", "ul"]):
            tag.decompose()
        return content.get_text(separator="\n", strip=True)
    except Exception as e:
        print(f"Ошибка обработки {url}: {e}")
        return ""

def assign_category(title):
    title_lower = title.lower()
    if any(kw in title_lower for kw in ["что такое", "всё о 3d-печати", "для чайников", "faq", "справочник", "как собрать"]):
        return "basics"
    if any(kw in title_lower for kw in ["fdm", "sla", "sls", "slm", "shs", "lom", "ebm", "dmls", "ebf", "mjm", "cjp", "dlp", "3dp", "sdl"]):
        return "technologies"
    if any(kw in title_lower for kw in ["pla", "abs", "pva", "pet", "нейлон", "laywoo", "ninjaflex", "laybrick", "фотополимер", "полистирол", "поликарбонат", "расходные материалы"]):
        return "materials"
    if any(kw in title_lower for kw in ["3d-принтер", "3d-ручка", "экструдер"]):
        return "equipment"
    if any(kw in title_lower for kw in ["cura", "repetier-host", "обработка моделей", "программа", "софт"]):
        return "software"
    if any(kw in title_lower for kw in ["деформация", "засор", "удешевление", "проблемы печати", "как выбрать филамент"]):
        return "defects"
    return "basics"

if __name__ == "__main__":
    with open("data/raw/3dtoday_wiki_links.json", "r", encoding="utf-8") as f:
        wiki_links = json.load(f)

    wiki_content = []
    for i, item in enumerate(wiki_links, 1):
        print(f"[{i}/{len(wiki_links)}] {item['title']}")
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

    print(f"✅ Сохранено {len(wiki_content)} страниц в data/processed/3dtoday_wiki_content_filled.json")
