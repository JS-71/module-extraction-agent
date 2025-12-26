from urllib.parse import urlparse, urljoin

def is_valid_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def normalize_url(base, link):
    return urljoin(base, link)
