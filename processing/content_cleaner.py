import trafilatura

def extract_clean_text(html: str) -> str:
    downloaded = trafilatura.extract(html, include_comments=False)
    return downloaded or ""
