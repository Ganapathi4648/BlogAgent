from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from blog_creation.crew import BlogCreation
import os

app = FastAPI()

BASE_PATH = os.path.dirname(os.path.abspath(__file__))
STATIC_PATH = os.path.join(BASE_PATH, "static")
app.mount("/static", StaticFiles(directory=STATIC_PATH), name="static")


@app.get("/")
def serve_home():
    return FileResponse(os.path.join(STATIC_PATH, "index.html"))


class AgentInput(BaseModel):
    topic: str


@app.post("/run-agent")
def run_agent(data: AgentInput):
    try:
        result = BlogCreation().crew().kickoff(inputs={"topic": data.topic})
        result_dict = result.dict()

        return {
            "status": "success",
            "blog": result_dict.get("raw", "")
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
