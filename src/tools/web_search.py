import httpx
from src.tools import BaseTool


class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Search the web for information. Input: search query."

    def run(self, query: str) -> str:
        try:
            response = httpx.get(
                "https://api.duckduckgo.com",
                params={"q": query, "format": "json", "no_html": 1},
                timeout=10,
            )
            data = response.json()
            return data.get("AbstractText", "No results found.")
        except Exception as e:
            return f"Search error: {e}"
