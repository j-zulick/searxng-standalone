"""Verify one real JSON search through the configured SearXNG instance."""
import argparse
import json
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen


def check(base_url):
    query = "repo:searxng/searxng"
    args = urlencode({"q": query, "format": "json", "engines": "github"})
    url = base_url.rstrip("/") + "/search?" + args
    with urlopen(url, timeout=30) as response:
        if response.headers.get_content_type() != "application/json":
            raise ValueError("Expected JSON; enable the json search format in settings.yml.")
        body = json.load(response)
    if body.get("query") != query:
        raise ValueError("Response does not identify the requested query.")
    for item in body.get("results", []):
        if item.get("url") == "https://github.com/searxng/searxng" and item.get("engine") == "github":
            return {"query": query, "engine": "github", "verified_url": item["url"]}
    raise ValueError(f"Expected repository missing. Upstream status: {body.get('unresponsive_engines')!r}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("base_url", nargs="?", default="http://127.0.0.1:8888")
    try:
        print(json.dumps(check(parser.parse_args().base_url), indent=2))
    except (URLError, ValueError, TimeoutError) as exc:
        parser.exit(1, f"Search check failed: {exc}\n")
