# Evaluation Instructions for StudyBuddy-AI-Agent

This file describes how to evaluate the orchestrator in demo mode.

## Step 1: Install requirements
pip install -r requirements.txt

## Step 2: Run Evaluation Script
python scripts/evaluate.py

## Step 3: View Results
Evaluation summary is saved to:
logs/eval_summary.json

## What Is Evaluated?
- Number of topics
- Days planned
- Successful run of orchestrator
- Quiz generation

## Notes
These metrics are lightweight because this is a demo-mode agent.
