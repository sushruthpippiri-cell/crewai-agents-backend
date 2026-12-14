# CrewAI Agents – FastAPI backend

Ten single-agent CrewAI crews exposed as POST routes `/agent1` … `/agent10`.

| Route | Agent |
|---|---|
| /agent1 | Research Assistant |
| /agent2 | Blog Writer |
| /agent3 | Code Reviewer |
| /agent4 | Travel Planner |
| /agent5 | Fitness Coach |
| /agent6 | Recipe Chef |
| /agent7 | Email Drafter |
| /agent8 | Study Tutor |
| /agent9 | Product Marketer |
| /agent10 | Summarizer |

## Run
```
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
uvicorn app:app --reload
```

## Use
```
curl -X POST localhost:8000/agent1 -H 'Content-Type: application/json' -d '{"input": "hello"}'
# -> {"output": "..."}
```
