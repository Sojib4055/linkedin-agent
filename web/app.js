const API_BASE = "http://localhost:8000/api";

const form = document.getElementById("generatorForm");
const topicInput = document.getElementById("topic");
const languageSelect = document.getElementById("language");
const output = document.getElementById("output");
const generateBtn = document.getElementById("generateBtn");
const copyBtn = document.getElementById("copyBtn");
const statusBadge = document.getElementById("statusBadge");
const resultWrapper = document.querySelector(".result-wrapper");

const setStatus = (message, state = "ready") => {
  if (!statusBadge) return;
  statusBadge.textContent = message;
  statusBadge.dataset.state = state;
};

const toggleLoading = (isLoading) => {
  if (!generateBtn) return;
  generateBtn.disabled = isLoading;
  generateBtn.classList.toggle("loading", isLoading);
  resultWrapper?.classList.toggle("loading", isLoading);
  setStatus(isLoading ? "Generating..." : "Standing by", isLoading ? "loading" : "ready");
};

const renderPost = (text) => {
  const sanitized = text.trim();
  output.textContent = sanitized;
  setStatus("Ready to copy", "success");
  if (copyBtn) {
    copyBtn.disabled = !sanitized;
  }
};

const showError = (message) => {
  console.error(message);
  output.textContent = `Error: ${message}`;
  setStatus("Something went wrong", "error");
};

const generatePost = async (event) => {
  event?.preventDefault();

  const topic = topicInput.value.trim();
  const language = languageSelect.value;

  if (!topic) {
    setStatus("Topic required", "error");
    topicInput.focus();
    return;
  }

  toggleLoading(true);
  output.textContent = "Drafting your post...";

  try {
    const response = await fetch(`${API_BASE}/generate`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ topic, language }),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || "API error");
    }

    const data = await response.json();
    renderPost(data.post || "The API did not return any content.");
  } catch (err) {
    showError(err.message || "Unexpected error");
  } finally {
    toggleLoading(false);
  }
};

const copyToClipboard = async () => {
  if (!copyBtn) return;
  const text = output.textContent.trim();
  if (!text || text.startsWith("Your post will")) {
    setStatus("Generate something first", "error");
    return;
  }

  try {
    await navigator.clipboard.writeText(text);
    setStatus("Copied to clipboard", "success");
  } catch {
    setStatus("Unable to copy", "error");
  }
};

form?.addEventListener("submit", generatePost);
copyBtn?.addEventListener("click", copyToClipboard);
