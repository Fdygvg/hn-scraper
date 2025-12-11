import requests
from bs4 import BeautifulSoup

class HackerNewsScraper:
    def __init__(self, url="https://news.ycombinator.com/", limit=5):
        self.url = url
        self.limit = limit

    def fetch_page(self):
        try:
            response = requests.get(self.url, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print("Could not fetch page:", e)
            return None

    def parse_top_stories(self, html):
        if not html:
            return []
        soup = BeautifulSoup(html, "html.parser")
        stories = soup.find_all("span", class_="titleline")
        results = []
        for story in stories[: self.limit]:
            a_tag = story.find("a")
            if not a_tag:
                continue
            results.append({
                "title": a_tag.get_text(strip=True),
                "link": a_tag.get("href")
            })
        return results

    def save_to_file(self, stories, filename="scraped_data.txt"):
        if not stories:
            print("No stories to save")
            return
        with open(filename, "w", encoding="utf-8") as f:
            f.write("Top Hacker News Stories:\n\n")
            for i, s in enumerate(stories, 1):
                f.write(f"{i}. {s['title']}\n")
                f.write(f"  {s['link']}\n\n")
        print("Saved :", filename)

    def run(self, filename="scraped_data.txt"):
        html = self.fetch_page()
        stories = self.parse_top_stories(html)
        self.save_to_file(stories, filename)


if __name__ == "__main__":
    scraper = HackerNewsScraper(limit=10)
    scraper.run()
