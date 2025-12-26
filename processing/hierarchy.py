from bs4 import BeautifulSoup

def extract_sections(soup):
    hierarchy = []
    current_module = None

    for tag in soup.find_all(["h1", "h2", "h3", "p", "li"]):
        if tag.name == "h2":
            current_module = {
                "title": tag.get_text(strip=True),
                "content": [],
                "subsections": []
            }
            hierarchy.append(current_module)

        elif tag.name == "h3" and current_module:
            current_module["subsections"].append({
                "title": tag.get_text(strip=True),
                "content": []
            })

        elif current_module:
            if current_module["subsections"]:
                current_module["subsections"][-1]["content"].append(tag.get_text())
            else:
                current_module["content"].append(tag.get_text())

    return hierarchy
