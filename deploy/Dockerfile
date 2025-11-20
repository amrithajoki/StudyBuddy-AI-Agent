# Demo Dockerfile 
# For full deployment to Vertex AI Agent Engine replace with ADK-based image.

FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "scripts/run_demo.py"]
