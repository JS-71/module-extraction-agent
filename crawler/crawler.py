import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from .url_utils import normalize_url
from tqdm import tqdm

class DocCrawler:
    def __init__(self, base_urls, max_pages=100):
        self.base_urls = base_urls
        self.visited = set()
        self.max_pages = max_pages
        self.pages = {}

    def crawl(self):
        for url in self.base_urls:
            self._crawl_url(url)
        return self.pages

    def _crawl_url(self, url):
        if url in self.visited or len(self.visited) >= self.max_pages:
            return

        try:
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                return

            self.visited.add(url)
            soup = BeautifulSoup(response.text, "html.parser")
            self.pages[url] = soup

            for link in soup.find_all("a", href=True):
                next_url = normalize_url(url, link["href"])
                if self._is_same_domain(url, next_url):
                    self._crawl_url(next_url)

        except Exception:
            pass

    def _is_same_domain(self, base, target):
        return urlparse(base).netloc == urlparse(target).netloc
