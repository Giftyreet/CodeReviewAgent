from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from graph.workflow import graph
from services.aggregator import run_review_pipeline
from services.gemini_service import call_gemini

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.get("/test-gemini")
def test_gemini():

    response = call_gemini(
        "Say hello to my Code Review Project"
    )

    return {
        "response": response
    }

class ReviewRequest(BaseModel):
    language: str
    code: str

@app.post("/review")
def review_code(request: ReviewRequest):

    result = graph.invoke({
        "language": request.language,
        "code": request.code,
        "selected_tools": [],
        "tool_results": {},
        "final_report": {}
    })

    return result

@app.options("/review")
def review_options():
    return {"message": "options works"}