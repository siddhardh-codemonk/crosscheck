# CrossCheck 🔍

**Phishing detector that explains why — not just what.**

## The Problem

Phishing attacks are the #1 entry point for cybercrime. Most tools just say "dangerous" without explaining why — leaving regular users just as vulnerable after the warning.

## The Solution

CrossCheck is a Chrome extension that analyzes URLs, emails, and suspicious text like a human security analyst — and tells you exactly why something is dangerous in plain English.

## Features

- 🔍 Real-time URL scanning via VirusTotal (70+ security engines)
- 🕵️ WHOIS domain age check — new domains are suspicious
- 🎭 Typosquat detection — catches paypa1.com vs paypal.com
- 🔒 HTTPS verification — flags unencrypted sites
- ⚠️ Urgency language detection — spots manipulation tactics
- 🤖 AI explanation via Groq LLM in plain English
- 🖱️ Right-click any text for instant CrossCheck
- 🎯 Color coded trust score 0-100

## Tech Stack

- Frontend: Chrome Extension Manifest V3
- Backend: Python FastAPI
- APIs: VirusTotal, Groq LLM
- Libraries: python-whois, python-dotenv

## Architecture
Chrome Extension (JS)
|
FastAPI Backend (Python)
/       |       
WHOIS  VirusTotal  Urgency
|
Groq LLM
|
Score + Explanation

## Setup

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create `backend/.env`:
GROQ_API_KEY=your_key
VIRUSTOTAL_API_KEY=your_key

Run:
```bash
uvicorn main:app --reload
```

### Extension

Open chrome://extensions
Enable Developer Mode
Click Load Unpacked
Select extension/ folder


## Scoring

| Score | Verdict |
|-------|---------|
| 70-100 | Safe ✅ |
| 40-69 | Suspicious ⚠️ |
| 0-39 | Phishing 🚨 |

## Attribution

Detective icon by Hilmy Abiyyu A. from Flaticon

## License

MIT