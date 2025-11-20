"""
Simple evaluation harness to test the agent on sample syllabi.
Outputs results to logs/eval_summary.json.
"""

import asyncio
import json
from agent.orchestrator import OrchestratorAgent

SAMPLES = ["sample_syllabus.json"]

async def run_all():
    orch = OrchestratorAgent()
    results = {}

    for sample in SAMPLES:
        with open(sample, "r") as f:
            syllabus = json.load(f)

        res = await orch.run(syllabus, user_id=sample)
        results[sample] = {
            "num_topics": len(syllabus.get("topics", [])),
            "plan_days": res["plan"]["days"]
        }

    # create logs folder if not exists
    import os
    if not os.path.exists("logs"):
        os.makedirs("logs")

    with open("logs/eval_summary.json", "w") as out:
        json.dump(results, out, indent=2)

    print("Evaluation saved to logs/eval_summary.json")


if __name__ == "__main__":
    asyncio.run(run_all())
