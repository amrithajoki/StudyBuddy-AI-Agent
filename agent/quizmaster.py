"""
QuizmasterAgent: generates simple questions and grades answers (demo mode).
In full mode, replace these with Gemini-powered LLM calls.
"""

class QuizmasterAgent:
    def __init__(self, llm=None):
        self.llm = llm  # placeholder for LLM if used later

    def generate_questions(self, topic, n=3):
        # Simple demo questions
        return [
            f"Explain the core idea of '{topic}' (Q{i+1})"
            for i in range(n)
        ]

    def grade(self, question, answer):
        # Demo grading: give 1 point if topic keyword appears in answer
        # Extract keyword from between quotes
        keywords = question.split("'")[1:2]
        score = 0

        if keywords:
            kw = keywords[0].split()[0]  # first word
            if kw.lower() in answer.lower():
                score = 1

        return {
            "question": question,
            "answer": answer,
            "score": score
        }

    def interactive_quiz(self, topics):
        """
        Demo-mode quiz:
        Generates a few questions for the first 3 topics
        and simulates dummy answers.
        """
        quiz_results = []
        for t in topics[:3]:
            questions = self.generate_questions(t, n=2)
            for q in questions:
                quiz_results.append({
                    "question": q,
                    "sample_answer": "demo answer",
                    "score": 0  # demo grading
                })

        return quiz_results
