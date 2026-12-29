import os
import json
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Literal, Optional
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = FastAPI(title="BriefReady", description="Premium AI Scoping Assistant")

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")
gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
client = genai.Client(api_key=api_key) if api_key else None

class ExtractedPoint(BaseModel):
    id: str
    category: Literal["Confirmed", "Unclear", "Missing"]
    text: str
    quote: Optional[str] = ""
    flagged_word: Optional[str] = None
    why_it_matters: Optional[str] = None

class AnalysisRequest(BaseModel):
    request_text: str

class AnalysisResponse(BaseModel):
    deliverables: List[str]
    features: List[str]
    constraints: List[str]
    dates: List[str]
    responsibilities: List[str]
    points: List[ExtractedPoint]
    clarification_questions: List[str]

@app.post("/api/analyze", response_model=AnalysisResponse)
def analyze_request(payload: AnalysisRequest):
    raw_text = payload.request_text.strip()
    if not raw_text:
        raise HTTPException(status_code=400, detail="Request text cannot be empty.")

    # Detailed Mock Data for UI presentation
    if not client:
        return {
            "deliverables": ["Mobile-First Website", "Online Menu System", "Contact Integration"],
            "features": ["Category Filtered Menu", "Interactive Contact Form", "SEO Optimization"],
            "constraints": ["Must be mobile responsive"],
            "dates": ["ASAP (Needs clarification)"],
            "responsibilities": ["Client provides photography", "Agency handles design/hosting"],
            "points": [
                {"id": "p1", "category": "Confirmed", "text": "Build a bakery website", "quote": "website for my bakery", "why_it_matters": "Primary project scope."},
                {"id": "p2", "category": "Confirmed", "text": "Include a menu page", "quote": "menu page", "why_it_matters": "Core functional requirement."},
                {"id": "p3", "category": "Unclear", "text": "Clarify design style", "quote": "modern", "flagged_word": "modern", "why_it_matters": "Subjective terms lead to rework."},
                {"id": "p4", "category": "Unclear", "text": "Define launch deadline", "quote": "ASAP", "flagged_word": "ASAP", "why_it_matters": "Urgency affects resource allocation."},
                {"id": "p5", "category": "Missing", "text": "Payment processing requirements", "quote": "", "why_it_matters": "Ordering online changes complexity."},
                {"id": "p6", "category": "Missing", "text": "Content ownership", "quote": "", "why_it_matters": "Uncertain content source delays projects."}
            ],
            "clarification_questions": [
                "What specific visual style or reference sites do you consider 'modern'?",
                "Do you have a specific hard date for the 'ASAP' launch?",
                "Should customers be able to pay for orders directly on the website?",
                "Who will be responsible for providing the high-quality photos of the bakery products?"
            ]
        }

    prompt = f"""
    Analyze this client request: "{raw_text}"
    Extract:
    1. Deliverables (explicit things being built)
    2. Features (specific functionality)
    3. Constraints (tech or business limits)
    4. Dates (deadlines or timelines)
    5. Responsibilities (who does what)

    Categorize points into:
    - Confirmed: Explicitly stated.
    - Unclear: Stated but vague (e.g. 'modern', 'ASAP').
    - Missing: Critical project aspects not mentioned.

    For Confirmed/Unclear, find the exact 'quote'.
    For each point, explain 'why_it_matters'.
    Generate 3-5 'clarification_questions' for Unclear/Missing items.

    Return ONLY valid JSON matching the schema.
    """

    try:
        response = client.models.generate_content(model=gemini_model, contents=prompt, config={"response_mime_type": "application/json"})
        data = json.loads(response.text)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
def health_check(): return {"status": "ok"}

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    if os.path.exists("static/index.html"): return FileResponse("static/index.html")
    return {"message": "BriefReady API active"}
