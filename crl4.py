import asyncio
from crawl4ai import AsyncWebCrawler
import pandas as pd

url="https://quotes.toscrape.com/"
def save_markdown(content, filename="crl4output.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

def markdown_to_csv(md_text, url, filename="output.csv"):
    sections = md_text.split("# ")

    data = []

    for sec in sections:
        if not sec.strip():
            continue

        lines = sec.split("\n", 1)
        title = lines[0].strip()
        content = lines[1].strip() if len(lines) > 1 else ""

        data.append({
            "url": url,
            "section": title,
            "content": content,
            "word_count": len(content.split())
        })

    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)

async def main():
    async with AsyncWebCrawler(verbose=True) as crawler:
        # result contains markdown, cleaned html, and more
        result = await crawler.arun(url="https://quotes.toscrape.com/")
        
        print("--- Extracted Markdown ---")
        content = result.markdown
        print("💾 Saving Markdown...")
        save_markdown(content) 
        print("📊 Creating CSV...")
        markdown_to_csv(content, url,"crl4.csv")
        print("✅ Done! Files saved: output.md + output.csv")

if __name__ == "__main__":
    asyncio.run(main())