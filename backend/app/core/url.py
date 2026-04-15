from urllib.parse import urlencode


def build_url(base_url: str, path: str, query_params: dict[str, str] | None = None) -> str:
    normalized_base = base_url.rstrip("/")
    normalized_path = "/" + path.lstrip("/")
    query = urlencode(query_params or {})
    return f"{normalized_base}{normalized_path}{f'?{query}' if query else ''}"
