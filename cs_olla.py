import requests
from bs4 import BeautifulSoup
import ollama
import pandas as pd


# -----------------------------
# 1. SCRAPE WEBSITE
# -----------------------------
def scrape_website(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    text = soup.get_text(separator="\n")

    lines = [line.strip() for line in text.splitlines()]
    text = "\n".join([line for line in lines if line])

    return text


# -----------------------------
# 2. CLEAN WITH OLLAMA
# -----------------------------
def clean_with_ollama(raw_text, model="qwen2.5-coder:3b"):
    prompt = f"""
You are a content cleaner.

TASK:
- Remove noise
- Structure into sections
- Output in Markdown with headings

FORMAT STRICTLY:
# Section Title
Content...

# Another Section
Content...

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
# 4. CONVERT MARKDOWN → CSV
# -----------------------------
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


# -----------------------------
# MAIN PIPELINE
# -----------------------------
if __name__ == "__main__":
    url = "https://www.amazon.in/s?k=laptop&crid=1W0FPSHBQVBTG&sprefix=la%2Caps%2C900&ref=nb_sb_noss_2"

    print("🔍 Scraping...")
    raw_data = scrape_website(url)

    print("🤖 Cleaning with Ollama...")
    cleaned_md = clean_with_ollama(raw_data)

    print("💾 Saving Markdown...")
    save_markdown(cleaned_md)

    print("📊 Creating CSV...")
    markdown_to_csv(cleaned_md, url)

    print("✅ Done! Files saved: output.md + output.csv")