import asyncio
import pandas as pd
import ollama

from crawl4ai import AsyncWebCrawler


# -----------------------------
# 1. SCRAPE USING CRAWL4AI
# -----------------------------
async def scrape_website(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=url)

        # Crawl4AI already gives clean markdown-like content
        content = result.markdown

        return content


# -----------------------------
# 2. CLEAN WITH OLLAMA
# -----------------------------
def clean_with_ollama(raw_text, model="qwen2.5-coder:3b"):
    prompt = f"""
You are a content cleaner.

TASK:
- Remove noise
- Keep only meaningful information
- Structure properly into sections
- Output clean Markdown

FORMAT:
# Title
Content

# Section
Content

CONTENT:
{raw_text[:12000]}
"""

    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


# -----------------------------
# 3. SAVE MARKDOWN
# -----------------------------
def save_markdown(content, filename="output.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)


# -----------------------------
# 4. MARKDOWN → CSV
# -----------------------------
def markdown_to_csv(md_text, url, filename="output.csv"):
    sections = md_text.split("# ")

    data = []

    for sec in sections:
        if not sec.strip():
            continue

        parts = sec.split("\n", 1)
        title = parts[0].strip()
        content = parts[1].strip() if len(parts) > 1 else ""

        data.append({
            "url": url,
            "section": title,
            "content": content,
            "word_count": len(content.split())
        })

    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)


# -----------------------------
# MAIN PIPELINE
# -----------------------------
async def main():
    url = "https://books.toscrape.com/"

    print("🕷️ Crawling with Crawl4AI...")
    raw_data = await scrape_website(url)

    print("🤖 Cleaning with Ollama...")
    cleaned_md = clean_with_ollama(raw_data)

    print("💾 Saving Markdown...")
    save_markdown(cleaned_md)

    print("📊 Creating CSV...")
    markdown_to_csv(cleaned_md, url)

    print("✅ Done! Files saved: output.md + output.csv")


if __name__ == "__main__":
    asyncio.run(main())