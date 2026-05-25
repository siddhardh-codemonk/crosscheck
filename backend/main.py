from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from checker import (check_whois, check_virustotal, 
                     check_https, check_typosquat)
from scorer import calculate_score, check_urgency
from explainer import explain

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class CheckRequest(BaseModel):
    url: str = ""
    text: str = ""

@app.post("/check")
async def check(req: CheckRequest):
    domain = ""
    whois_result = {"flagged": False, "reason": ""}
    vt_result = {"flagged": False, "reason": ""}
    https_result = {"flagged": False, "reason": ""}
    typosquat_result = {"flagged": False, "reason": ""}

    if req.url:
        try:
            domain = req.url.split("/")[2]
        except:
            domain = req.url

        whois_result = check_whois(domain)
        vt_result = check_virustotal(req.url)
        https_result = check_https(req.url)
        typosquat_result = check_typosquat(domain)

    urgency_result = check_urgency(req.text)

    result = calculate_score(
        whois_result, vt_result, https_result,
        typosquat_result, urgency_result
    )

    explanation = explain(
        result["score"],
        result["verdict"],
        result["reasons"],
        req.text or req.url
    )

    return {
        "score": result["score"],
        "verdict": result["verdict"],
        "reasons": result["reasons"],
        "explanation": explanation
    }

@app.get("/")
def root():
    return {"status": "CrossCheck backend running"}