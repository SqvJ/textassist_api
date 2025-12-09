
from fastapi import FastAPI
from pydantic import BaseModel
from .analyzer import analyze_text
from .generator import generate_suggestions
from .modes import MODES

app = FastAPI(title="TextAssist API", version="0.1.0")

class Request(BaseModel):
    text: str
    mode: str

@app.get("/modes")
def list_modes():
    return {"modes": list(MODES.keys())}

@app.post("/analyze")
def analyze(req: Request):
    analysis = analyze_text(req.text, req.mode)
    m = MODES.get(req.mode, MODES["一般会話"])
    length = analysis["length"]
    if length < m.target_min_len:
        length_score = int(50 * length / m.target_min_len) if m.target_min_len > 0 else 50
    elif length > m.target_max_len:
        over = length - m.target_max_len
        penalty = min(50, over // 5)
        length_score = max(0, 100 - penalty)
    else:
        length_score = 90
    analysis["length_score"] = length_score
    return {"mode": req.mode, "analysis": analysis}

@app.post("/suggest")
def suggest(req: Request):
    analysis = analyze_text(req.text, req.mode)
    suggestions = generate_suggestions(req.text, req.mode, analysis)
    return {"mode": req.mode, "suggestions": suggestions}

@app.post("/full")
def full(req: Request):
    analysis_resp = analyze(req)
    suggestions = generate_suggestions(req.text, req.mode, analysis_resp["analysis"])
    return {
        "mode": req.mode,
        "analysis": analysis_resp["analysis"],
        "suggestions": suggestions
    }
