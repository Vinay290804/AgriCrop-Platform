const form = document.getElementById("diseaseForm");
const imageInput = document.getElementById("image");
const preview = document.getElementById("preview");
const result = document.getElementById("result");

imageInput.addEventListener("change", () => {
  const file = imageInput.files[0];
  if (!file) return;
  preview.innerHTML = `<img src="${URL.createObjectURL(file)}" alt="Selected leaf image">`;
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(form);
  result.innerHTML = `<p class="muted">Analyzing leaf image...</p>`;
  try {
    const prediction = await apiPost("/disease/predict", data, { form: true });
    const found = prediction.disease !== "Healthy";
    result.innerHTML = `
      <div class="result">
        <h3>${found ? "Disease Found" : "Crop Looks Healthy"}</h3>
        <p><strong>Crop:</strong> ${prediction.crop_type}</p>
        <p><strong>Disease:</strong> ${prediction.disease}</p>
        <p><strong>Severity:</strong> <span class="badge ${severityClass(prediction.risk_level)}">${prediction.risk_level}</span></p>
        <p><strong>Affected area:</strong> ${prediction.infected_leaf_percentage}%</p>
        <p><strong>Urgency:</strong> ${prediction.urgency}</p>
        <p><strong>Cause:</strong> ${prediction.cause}</p>
        <p><strong>How to reduce:</strong></p>
        <ul>${prediction.recommended_actions.map((action) => `<li>${action}</li>`).join("")}</ul>
        <p><strong>Recommended spray:</strong> ${prediction.recommended_product}</p>
        <p><strong>Dose:</strong> ${prediction.dose}</p>
        <p><strong>Spray every:</strong> ${prediction.spray_schedule}</p>
        <p><strong>Expected recovery:</strong> ${prediction.expected_recovery}</p>
      </div>
    `;
  } catch (error) {
    result.innerHTML = `<p class="result">${error.message}</p>`;
  }
});
