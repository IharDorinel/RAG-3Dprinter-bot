import requests
from bs4 import BeautifulSoup
import urllib.parse
import json

BASE_URL = "https://3dtoday.ru/wiki"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

def collect_wiki_links(base_url):
    try:
        response = requests.get(base_url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        links = []
        content_div = soup.find("div", class_="wiki-content") or soup

        for a in content_div.find_all("a", href=True):
            href = a["href"]
            if href.startswith("/wiki") and not href.startswith("/wiki?") and "#" not in href:
                url = urllib.parse.urljoin(BASE_URL, href)
                title = a.get_text(strip=True)
                if title:
                    links.append({"title": title, "url": url})
        # убираем дубликаты по url
        return list({link['url']: link for link in links}.values())
    except Exception as e:
        print(f"Ошибка при сборе ссылок: {e}")
        return []

if __name__ == "__main__":
    print("Собираем ссылки Wiki 3Dtoday...")
    wiki_links = collect_wiki_links(BASE_URL)
    print(f"Найдено ссылок: {len(wiki_links)}")

    # Сохраняем в raw
    with open("data/raw/3dtoday_wiki_links.json", "w", encoding="utf-8") as f:
        json.dump(wiki_links, f, ensure_ascii=False, indent=2)
    print("✅ Ссылки сохранены в data/raw/3dtoday_wiki_links.json")
