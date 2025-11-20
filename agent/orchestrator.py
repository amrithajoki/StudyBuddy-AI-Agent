"""
Top-level OrchestratorAgent (demo-mode).
Coordinates fetcher, summarizer, planner, quizmaster, and simple memory.
"""

import asyncio
from .tools import SyllabusParser
from .fetcher import ResourceFetcherAgent
from .summarizer import SummarizerAgent
from .planner import PlannerAgent
from .quizmaster import QuizmasterAgent


class MemoryBank:
    """Simple in-memory store for demo mode."""
    def __init__(self):
        self.store = {}

    def save(self, user_id, data):
        if user_id not in self.store:
            self.store[user_id] = []
        self.store[user_id].append(data)

    def get(self, user_id):
        return self.store.get(user_id, [])


class OrchestratorAgent:
    """
    Main agent that:
    1. Parses the syllabus
    2. Fetches resources (demo-mode)
    3. Summarizes them
    4. Creates a study plan
    5. Generates a small quiz
    6. Saves results to memory
    """

    def __init__(self, tools=None):
        self.parser = SyllabusParser()

        tools = tools or {}
        self.fetcher = ResourceFetcherAgent(
            tools={"web": tools.get("web"), "pdf": tools.get("pdf")}
        )
        self.summarizer = SummarizerAgent()
        self.planner = PlannerAgent()
        self.quizmaster = QuizmasterAgent()
        self.memory = MemoryBank()

    async def run(self, syllabus, user_id="demo_user", prefs=None):
        # Step 1: parse syllabus
        topics = self.parser.parse(syllabus)

        # Step 2: fetch resources
        fetch_results = await self.fetcher.run(topics)

        # Flatten downloads for summarizer
        downloads = [
            d
            for topic_res in fetch_results
            for d in topic_res.get("downloads", [])
        ]

        # Step 3: summarize downloads
        compacted_text = self.summarizer.run(downloads)

        # Step 4: generate study plan
        plan = self.planner.generate_plan(
            topics,
            days=(prefs or {}).get("days_to_prepare", 7),
            hours_per_day=(prefs or {}).get("daily_hours", 2)
        )

        # Step 5: quiz
        quiz = self.quizmaster.interactive_quiz(topics)

        # Step 6: save to memory
        self.memory.save(user_id, {
            "plan": plan,
            "quiz": quiz
        })

        return {
            "plan": plan,
            "compacted": compacted_text,
            "quiz": quiz
        }


# Demo runner for CLI
async def demo_runner():
    orch = OrchestratorAgent()
    import json

    with open("sample_syllabus.json", "r") as f:
        syllabus = json.load(f)

    result = await orch.run(
        syllabus,
        user_id="amrithajoki",
        prefs=syllabus.get("preferences", {})
    )

    print("\nDemo output:\n")
    print(result)


if __name__ == "__main__":
    asyncio.run(demo_runner())
