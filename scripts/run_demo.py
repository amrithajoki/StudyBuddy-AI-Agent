"""
Helper to run the orchestrator demo from CLI.
"""

import asyncio
from agent.orchestrator import OrchestratorAgent
import json

async def main():
    orch = OrchestratorAgent()
    with open("sample_syllabus.json", "r") as f:
        syllabus = json.load(f)

    result = await orch.run(
        syllabus,
        user_id="amrithajoki",
        prefs=syllabus.get("preferences", {})
    )

    print("\nDemo result:\n")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
