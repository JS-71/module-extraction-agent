from crawler.crawler import DocCrawler
from processing.hierarchy import extract_sections
from inference.module_infer import infer_modules

def extract_modules(urls):
    crawler = DocCrawler(urls)
    pages = crawler.crawl()

    all_sections = []
    for soup in pages.values():
        all_sections.extend(extract_sections(soup))

    modules = infer_modules(all_sections)
    return modules


# CLI support (optional but useful)
if __name__ == "__main__":
    import argparse, json

    parser = argparse.ArgumentParser()
    parser.add_argument("--urls", nargs="+", required=True)
    args = parser.parse_args()

    result = extract_modules(args.urls)
    print(json.dumps(result, indent=2))
