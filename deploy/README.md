# Deployment Guide (Demo Mode)

This directory contains deployment scaffolding for future use with:

- Vertex AI Agent Engine
- ADK-based runtime images
- Cloud Run

In demo mode, these files are placeholders and not required for Kaggle submission.

## Files

### Dockerfile
Basic Python image that runs the demo script.

### agent.yaml
Template configuration for an ADK agent.

## Next Steps (optional)
- Replace mock tools in `agent/tools.py` with real ADK tools.
- Use Gemini LLM calls in the summarizer and quizmaster agents.
- Package and deploy using `gcloud run deploy` or Agent Engine.
