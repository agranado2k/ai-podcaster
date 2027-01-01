"""The fetcher's live adapter: one page over HTTPS, as text."""
from urllib.request import Request, urlopen

_USER_AGENT = "podcaster/0 (a daily AI news podcast)"


class HttpFetcher:
    """Reads a page with the standard library; an unreadable page raises `OSError`."""

    def __init__(self, timeout: float = 30.0) -> None:
        self._timeout = timeout

    def fetch(self, url: str) -> str:
        request = Request(url, headers={"User-Agent": _USER_AGENT})
        with urlopen(request, timeout=self._timeout) as response:
            body: bytes = response.read()
            charset = response.headers.get_content_charset() or "utf-8"
        return body.decode(charset, errors="replace")
