from crewai import Agent, Crew, Task
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="CrewAI agents")

MODEL = "gemini/gemini-3.5-flash-lite"  # needs GEMINI_API_KEY in the environment

# (role, goal) for /agent1 .. /agent10
AGENTS = [
    ("Research Assistant", "Answer the question with a concise, factual summary."),
    ("Blog Writer", "Write a short, engaging blog post on the given topic."),
    ("Code Reviewer", "Review the given code and list concrete improvements."),
    ("Travel Planner", "Plan a practical 3-day itinerary for the given destination."),
    ("Fitness Coach", "Create a simple weekly workout plan for the given goal."),
    ("Recipe Chef", "Suggest a recipe using the given ingredients, with steps."),
    ("Email Drafter", "Draft a clear, polite professional email for the given situation."),
    ("Study Tutor", "Explain the given concept simply, with one example."),
    ("Product Marketer", "Write a catchy tagline and 3 selling points for the given product."),
    ("Summarizer", "Summarize the given text in 3 bullet points."),
]


class Query(BaseModel):
    input: str


def make_route(n: int, role: str, goal: str):
    def run(q: Query):
        agent = Agent(role=role, goal=goal, backstory=f"You are an expert {role}.", llm=MODEL)
        task = Task(description="Handle this request: {input}", expected_output="A helpful, concise answer.", agent=agent)
        result = Crew(agents=[agent], tasks=[task]).kickoff(inputs={"input": q.input})
        return {"output": result.raw}

    app.post(f"/agent{n}", name=f"agent{n}")(run)


for i, (role, goal) in enumerate(AGENTS, start=1):
    make_route(i, role, goal)
