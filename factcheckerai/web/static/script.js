const form = document.getElementById("analyzeForm");
const statusDiv = document.getElementById("status");
const resultDiv = document.getElementById("result");
const scoreCircle = document.getElementById("scoreCircle");
const comment = document.getElementById("comment");
const analyzeBtn = document.querySelector("button");

// ----------------------------
// Utility Functions
// ----------------------------

function resetUI() {
    statusDiv.classList.add("hidden");
    resultDiv.classList.add("hidden");
    statusDiv.innerHTML = "";
    statusDiv.classList.remove("fade-out");
    scoreCircle.textContent = "--";
    comment.textContent = "Result will appear here.";
    analyzeBtn.disabled = false;
    analyzeBtn.style.opacity = "1";
    analyzeBtn.style.cursor = "pointer";
}

function showLoading() {
    // reset loader state completely
    statusDiv.classList.remove("hidden", "fade-out");
    resultDiv.classList.add("hidden");
    statusDiv.innerHTML = `
        <div class="ai-analyzing">
            <div class="loader-glow"></div>
            <p class="dots-text">Analyzing video with AI<span class="dots"></span></p>
        </div>
    `;
    statusDiv.style.opacity = "1";
}

// ----------------------------
// Event Listeners
// ----------------------------

window.addEventListener("beforeunload", resetUI);

form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const url = document.getElementById("urlInput").value.trim();
    if (!url) return alert("Please paste a video URL");

    // Start fresh
    showLoading();
    analyzeBtn.disabled = true;
    analyzeBtn.style.opacity = "0.6";
    analyzeBtn.style.cursor = "not-allowed";

    try {
        const formData = new FormData();
        formData.append("url", url);

        const response = await fetch("/analyze", {
            method: "POST",
            body: formData,
        });
        const data = await response.json();

        if (data.error) throw new Error(data.error);

        // graceful transition
        setTimeout(() => {
            statusDiv.classList.add("fade-out");
            setTimeout(() => {
                statusDiv.classList.add("hidden");
                showResult(data);
                analyzeBtn.disabled = false;
                analyzeBtn.style.opacity = "1";
                analyzeBtn.style.cursor = "pointer";
            }, 600);
        }, 800);

    } catch (err) {
        statusDiv.innerHTML = `<p class="error">❌ ${err.message}</p>`;
        analyzeBtn.disabled = false;
        analyzeBtn.style.opacity = "1";
        analyzeBtn.style.cursor = "pointer";
    }
});

// ----------------------------
// Result Renderer
// ----------------------------

function showResult(data) {
    resultDiv.classList.remove("hidden");
    resultDiv.classList.add("fade-in");

    const percentage = Math.round(data.accuracy * 100);
    scoreCircle.textContent = percentage + "%";
    comment.textContent = data.comment;

    let color;
    if (data.accuracy > 0.75) color = "#4caf50";
    else if (data.accuracy > 0.4) color = "#ffb300";
    else color = "#f44336";

    scoreCircle.style.borderColor = color;
    scoreCircle.style.color = color;
}
