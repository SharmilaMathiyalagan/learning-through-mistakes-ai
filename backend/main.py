from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai

import traceback

# --------------------------------
# FastAPI app
# --------------------------------
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins (OK for hackathon)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------
# Configure Gemini
# --------------------------------
genai.configure(api_key="AIzaSyD5-Hr7pGPKTkxJv2xDcaC_i5brOuChmHc")

# --------------------------------
# Dynamically find a working model
# --------------------------------
def get_working_model():
    for m in genai.list_models():
        if "generateContent" in m.supported_generation_methods:
            print("✅ Using model:", m.name)
            return genai.GenerativeModel(m.name)

    raise RuntimeError("No supported Gemini model found for generateContent")

model = get_working_model()

# --------------------------------
# Core system prompt
# --------------------------------
MASTER_PROMPT = """
You are an expert teacher and cognitive scientist.

Your task is NOT just to answer questions,
but to analyze how learners misunderstand concepts.

For every question:
1. Solve it correctly.
2. Generate 3 realistic wrong answers.
3. For EACH wrong answer:
   - Why it feels correct to the learner
   - The misconception behind it
   - Where the reasoning breaks
4. Rebuild the correct mental model clearly.
5. End with one practical tip to avoid this mistake forever.

Focus on thinking, not memorization.
"""

# --------------------------------
# Request schema
# --------------------------------
class Question(BaseModel):
    question: str

# --------------------------------
# API endpoint
# --------------------------------
@app.post("/analyze")
def analyze_question(data: Question):
    try:
        prompt = f"""
Question:
{data.question}

Explain using the Learning Through Mistakes approach.
"""

        response = model.generate_content(
            MASTER_PROMPT + prompt
        )

        return {
            "result": response.text
        }

    except Exception as e:
        print("🔥 ERROR:")
        traceback.print_exc()
        return {
            "error": str(e)
        }
