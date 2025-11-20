"""
Basic tool wrappers (demo-mode). Replace with ADK tools for full mode.
"""
import asyncio

class WebSearchTool:
    async def search(self, query, top_k=5):
        # Demo-mode: return mocked search results
        await asyncio.sleep(0.1)
        return [
            {
                "title": f"Result for {query}",
                "url": f"https://example.com/search?q={query}"
            }
        ]

class PDFDownloadTool:
    async def download(self, url):
        await asyncio.sleep(0.05)
        return {
            "url": url,
            "text": "This is demo text downloaded from " + url
        }

class SyllabusParser:
    def parse(self, syllabus_text_or_json):
        # Accept JSON dict or simple text input
        if isinstance(syllabus_text_or_json, dict):
            return syllabus_text_or_json.get("topics", [])
        if isinstance(syllabus_text_or_json, str):
            return [
                line.strip()
                for line in syllabus_text_or_json.splitlines()
                if line.strip()
            ]
        return []
