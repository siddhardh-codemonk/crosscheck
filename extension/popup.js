const BACKEND = "http://localhost:8000";

document.addEventListener("DOMContentLoaded", async () => {
  // Auto fill from context menu selection
  const stored = await chrome.storage.local.get(["selectedText", "pageUrl"]);
  if (stored.selectedText) {
    document.getElementById("textInput").value = stored.selectedText;
    chrome.storage.local.remove(["selectedText"]);
  }
  if (stored.pageUrl) {
    document.getElementById("urlInput").value = stored.pageUrl;
    chrome.storage.local.remove(["pageUrl"]);
  }

  // Also get current tab URL
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab && !document.getElementById("urlInput").value) {
    document.getElementById("urlInput").value = tab.url;
  }
});

document.getElementById("checkBtn").addEventListener("click", async () => {
  const url = document.getElementById("urlInput").value.trim();
  const text = document.getElementById("textInput").value.trim();

  if (!url && !text) {
    alert("Enter a URL or paste some text first!");
    return;
  }

  // Show loading
  document.getElementById("loading").classList.remove("hidden");
  document.getElementById("result").classList.add("hidden");

  try {
    const response = await fetch(`${BACKEND}/check`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url, text })
    });

    const data = await response.json();
    showResult(data);
  } catch (err) {
    alert("Backend not running! Start uvicorn first.");
  } finally {
    document.getElementById("loading").classList.add("hidden");
  }
});

function showResult(data) {
  const result = document.getElementById("result");
  const scoreCircle = document.getElementById("scoreCircle");
  const scoreValue = document.getElementById("scoreValue");
  const verdict = document.getElementById("verdict");
  const reasons = document.getElementById("reasons");
  const explanation = document.getElementById("explanation");

  // Set score
  scoreValue.textContent = data.score;

  // Set color based on verdict
  scoreCircle.className = "score-circle";
  verdict.className = "verdict";

  if (data.verdict === "Safe") {
    scoreCircle.classList.add("safe");
    verdict.classList.add("safe");
    verdict.textContent = "✅ Safe";
  } else if (data.verdict === "Suspicious") {
    scoreCircle.classList.add("suspicious");
    verdict.classList.add("suspicious");
    verdict.textContent = "⚠️ Suspicious";
  } else {
    scoreCircle.classList.add("phishing");
    verdict.classList.add("phishing");
    verdict.textContent = "🚨 Phishing Detected";
  }

  // Set reasons
  if (data.reasons.length > 0) {
    reasons.innerHTML = "<strong>Why:</strong><br>" + 
      data.reasons.map(r => `• ${r}`).join("<br>");
  } else {
    reasons.innerHTML = "• No suspicious patterns found";
  }

  // Set explanation
  explanation.textContent = data.explanation;

  result.classList.remove("hidden");
}