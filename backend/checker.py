import whois
import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")

def check_whois(domain: str):
    result = {"age_days": None, "flagged": False, "reason": ""}
    try:
        w = whois.whois(domain)
        creation = w.creation_date
        if isinstance(creation, list):
            creation = creation[0]
        if creation:
            age = (datetime.now() - creation).days
            result["age_days"] = age
            if age < 30:
                result["flagged"] = True
                result["reason"] = f"Domain only {age} days old"
    except Exception as e:
        result["flagged"] = True
        result["reason"] = "Domain WHOIS lookup failed"
    return result

def check_virustotal(url: str):
    result = {"malicious": 0, "flagged": False, "reason": ""}
    try:
        headers = {"x-apikey": VIRUSTOTAL_API_KEY}
        r = requests.post(
            "https://www.virustotal.com/api/v3/urls",
            headers=headers,
            data={"url": url}
        )
        if r.status_code == 200:
            analysis_id = r.json()["data"]["id"]
            analysis = requests.get(
                f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
                headers=headers
            )
            stats = analysis.json()["data"]["attributes"]["stats"]
            malicious = stats.get("malicious", 0)
            result["malicious"] = malicious
            if malicious > 0:
                result["flagged"] = True
                result["reason"] = f"Flagged by {malicious} security engines on VirusTotal"
    except Exception as e:
        result["reason"] = "VirusTotal check failed"
    return result

def check_https(url: str):
    if url.startswith("http://"):
        return {"flagged": True, "reason": "Site uses HTTP not HTTPS"}
    return {"flagged": False, "reason": ""}

def check_typosquat(domain: str):
    known_brands = [
        "paypal", "google", "facebook", "amazon", "microsoft",
        "apple", "netflix", "instagram", "twitter", "linkedin",
        "sbi", "hdfc", "icici", "paytm", "flipkart"
    ]
    result = {"flagged": False, "reason": ""}
    domain_lower = domain.lower()
    for brand in known_brands:
        if brand not in domain_lower:
            # check character substitution like paypa1, g00gle
            similarity = similar(brand, domain_lower.split(".")[0])
            if 0.7 < similarity < 1.0:
                result["flagged"] = True
                result["reason"] = f"Domain looks like typosquat of '{brand}'"
                break
    return result

def similar(a, b):
    from difflib import SequenceMatcher
    return SequenceMatcher(None, a, b).ratio()