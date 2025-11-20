StudyBuddy-AI-Agent

StudyBuddy — Multi-Agent Exam Prep Concierge

Author: Amritha Joki  
GitHub: https://github.com/amrithajoki



 🌟 Overview  
StudyBuddy is a multi-agent concierge built with Google's Agent Development Kit (ADK) and Gemini.  
It:

- Fetches resources  
- Summarizes educational content  
- Creates multi-day study plans  
- Generates practice quizzes  
- Stores learner progress in a Memory Bank  

The project includes a **demo-mode version** (no API keys needed) suitable for Kaggle submission and a **full ADK-ready template** for real deployment later.


🚀 Features

Multi-Agent Workflow
- Orchestrator agent  
- ResourceFetcher agent 
- Summarizer agent
- Planner agent  
- Quizmaster agent

 Tooling
- Web search tool (demo-mode mocked)
- PDF downloader (mocked)
- Code execution hooks (optional for full ADK mode)

 Memory  
- In-memory session memory  
- Long-term learner profile store (Memory Bank)

Observability  
- Logging for fetcher, summarizer, and planner operations  
- Evaluation harness included  



 🛠 Getting Started (Local Development)

 1. Requirements  
   Python 3.9 – 3.13

 2. Install dependencies  
    pip install -r requirements.txt
 3. Run the demo (CLI) 
    python scripts/run_demo.py 
 4. Run the Streamlit app  
    streamlit run app/streamlit_app.py
 5. Full-mode setup (for later)
- Replace demo tools in `agent/tools.py` with real ADK tools  
- Add Gemini API calls  
- Add real Web Search, PDF parsing, and LLM summarization  
- Follow deployment instructions in `deploy/README.md`


📁 Repository Layout  

  StudyBuddy-AI-Agent/
├─ agent/  Orchestrator + subagents (fetcher, summarizer, planner, quizmaster)
├─ app/ Streamlit demo UI
├─ deploy/  Deployment files (Dockerfile, agent.yaml)
├─ scripts/ Run and evaluation scripts
├─ notebooks/ Kaggle notebook materials
├─ sample_syllabus.json
├─ requirements.txt
├─ README.md
└─ LICENSE

🔒 Notes  
- ❗ Do NOT commit any API keys 
- All demo runs operate in mock mode (safe for Kaggle Notebook)
- Full LLM integration is optional and not required for submission
- Evaluation metrics are included in `scripts/evaluate.py`



🏆 Kaggle Submission Checklist  
- [ ] Title: StudyBuddy — Multi-Agent Exam Prep Concierge 
- [ ] Track: Concierge Agents  
- [ ] GitHub repo link (this repo)  
- [ ] Kaggle notebook (demo-mode)  
- [ ] README included  
- [ ] Optional video link  




