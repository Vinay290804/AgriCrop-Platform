const form = document.getElementById("assistantForm");
const result = document.getElementById("assistantResult");
const question = document.getElementById("question");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  result.innerHTML = `<p class="muted">Checking advice...</p>`;
  try {
    const data = await apiPost("/assistant/ask", Object.fromEntries(new FormData(form).entries()));
    result.innerHTML = `
      <div class="result">
        <h3>${data.possible_disease}</h3>
        <p>${data.message}</p>
        <p><strong>How to reduce:</strong></p>
        <ul>${data.treatment.actions.map((action) => `<li>${action}</li>`).join("")}</ul>
        <p><strong>Spray:</strong> ${data.treatment.product}</p>
        <p><strong>Dose:</strong> ${data.treatment.dose}</p>
      </div>
    `;
  } catch (error) {
    result.innerHTML = `<p class="result">${error.message}</p>`;
  }
});

document.getElementById("voiceButton").addEventListener("click", () => {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    result.innerHTML = `<p class="result">Voice input is not supported in this browser. Type your question instead.</p>`;
    return;
  }
  const recognition = new SpeechRecognition();
  recognition.lang = document.getElementById("language").value === "hi" ? "hi-IN" : document.getElementById("language").value === "te" ? "te-IN" : "en-IN";
  recognition.onresult = (event) => {
    question.value = event.results[0][0].transcript;
  };
  recognition.start();
});

