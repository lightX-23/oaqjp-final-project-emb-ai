async function RunSentimentAnalysis() {
    const input = document.getElementById("textToAnalyze");
    const output = document.getElementById("system_response");
    const text = input.value.trim();

    if (!text) {
        output.textContent = "Invalid text! Please try again!";
        return;
    }

    try {
        const response = await fetch("/emotionDetector", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ textToAnalyze: text })
        });
        output.textContent = await response.text();
    } catch (error) {
        output.textContent = "Unable to contact the emotion detection service.";
    }
}
