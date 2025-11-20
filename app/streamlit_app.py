import streamlit as st
import asyncio
import json
from agent.orchestrator import OrchestratorAgent

st.set_page_config(page_title="StudyBuddy AI Agent", page_icon="📚")

st.title("📚 StudyBuddy — Multi-Agent Exam Prep Concierge")

st.write("This is a demo-mode interface. No API keys required.")

# Load syllabus
with open("sample_syllabus.json", "r") as f:
    sample_syllabus = json.load(f)

preferences = sample_syllabus.get("preferences", {})

if st.button("Run StudyBuddy Agent"):
    with st.spinner("Running the multi-agent workflow..."):
        orch = OrchestratorAgent()
        result = asyncio.run(
            orch.run(sample_syllabus, prefs=preferences)
        )

    st.subheader("📆 Study Plan")
    st.json(result["plan"])

    st.subheader("📝 Summary (compacted)")
    st.write(result["compacted"])

    st.subheader("❓ Quiz (demo mode)")
    st.json(result["quiz"])
else:
    st.info("Click the button above to generate the plan, summary, and quiz!")
