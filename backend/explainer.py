import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def explain(score: int, verdict: str, reasons: list, text: str):
    try:
        reasons_text = "\n".join(reasons) if reasons else "No specific flags"
        prompt = f"""
You are a cybersecurity assistant. Analyze this phishing detection result 
and explain it in simple language for a non-technical user in 2-3 sentences.

Trust Score: {score}/100
Verdict: {verdict}
Flags detected:
{reasons_text}

Analyzed text snippet: {text[:300]}

Give a clear, simple explanation of why this is or isn't dangerous.
Do not use technical jargon.
"""
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150
        )
        return response.choices[0].message.content
    except Exception as e:
        return "Could not generate explanation."