from fastapi import FastAPI
from dotenv import load_dotenv
import google.generativeai as genai
import os
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.get("/test-gemini")
def test_gemini():

    response = model.generate_content(
        "Say hello to my Code Review Project"
    )

    return {
        "response": response.text
    }