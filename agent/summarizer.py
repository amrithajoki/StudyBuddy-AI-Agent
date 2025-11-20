"""
SummarizerAgent: chunk & summarize documents. 
Demo uses simple heuristics. In full mode, call Gemini or ADK LLM.
"""

class SummarizerAgent:
    def __init__(self, llm=None):
        self.llm = llm  # placeholder for future Gemini/LLM client

    def summarize_text(self, text, max_sentences=3):
        # Simple demo summarizer: take first N sentences
        sentences = text.split(".")
        sentences = [s.strip() for s in sentences if s.strip()]
        return ". ".join(sentences[:max_sentences]) + ("." if sentences else "")

    def compact_context(self, summaries):
        # Combine multiple summaries into one compact block
        return "\n---\n".join(summaries)

    def run(self, downloads):
        summaries = []
        for d in downloads:
            text = d.get("text", "")
            summaries.append(self.summarize_text(text))
        return self.compact_context(summaries)
