"""
PlannerAgent: produce a multi-day study plan from topics and user preferences.
"""

class PlannerAgent:
    def __init__(self):
        pass

    def generate_plan(self, topics, days=7, hours_per_day=2):
        # Simple round-robin topic distribution
        plan = {}
        total_topics = len(topics)

        if total_topics == 0:
            return {"days": days, "hours_per_day": hours_per_day, "plan": {}}

        # Topics per day (ceil)
        per_day = max(1, -(-total_topics // days))

        day = 1
        index = 0

        while index < total_topics:
            day_key = f"Day {day}"
            plan[day_key] = topics[index:index + per_day]
            index += per_day
            day += 1

        return {
            "days": days,
            "hours_per_day": hours_per_day,
            "plan": plan
        }
