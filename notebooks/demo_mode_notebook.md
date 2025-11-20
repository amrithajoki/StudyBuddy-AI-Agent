# StudyBuddy-AI-Agent — Kaggle Demo Notebook Guide

This file explains how to build your Kaggle Notebook for the capstone project.

## Notebook Structure

1. **Title**
   - StudyBuddy — Multi-Agent Exam Prep Concierge

2. **Description**
   - Demonstration of the StudyBuddy demo-mode agent.

3. **Installation Cell**
!pip install streamlit fastapi requests aiohttp pydantic google-cloud-aiplatform

4. **Import Orchestrator**
from agent.orchestrator import OrchestratorAgent
import json, asyncio

5. **Load Syllabus**
syllabus = {
"topics": ["Kinematics", "Sensors", "ARM Cortex-M"],
"preferences": {"days_to_prepare": 5, "daily_hours": 2}
}


6. **Run Agent**
async def run():
orch = OrchestratorAgent()
res = await orch.run(syllabus, prefs=syllabus["preferences"])
print(res)

asyncio.run(run())



7. **Output Sections**
- Plan  
- Summary  
- Quiz  

## Notes
- Notebook runs fully offline (demo mode).
- Safe for Kaggle GPU/CPU environments.
