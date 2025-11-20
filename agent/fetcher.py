"""
ResourceFetcherAgent: runs parallel searches and downloads.
Demo-mode implementation — swap tools with ADK tools for full mode.
"""
import asyncio
from .tools import WebSearchTool, PDFDownloadTool

class ResourceFetcherAgent:
    def __init__(self, tools=None):
        self.web = tools.get("web") if tools else WebSearchTool()
        self.pdf = tools.get("pdf") if tools else PDFDownloadTool()

    async def fetch_for_topic(self, topic):
        hits = await self.web.search(topic, top_k=3)
        downloads = []
        for h in hits:
            downloads.append(await self.pdf.download(h["url"]))
        return {
            "topic": topic,
            "hits": hits,
            "downloads": downloads
        }

    async def run(self, topics):
        tasks = [self.fetch_for_topic(t) for t in topics]
        results = await asyncio.gather(*tasks)
        return results
