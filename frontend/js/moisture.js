const form = document.getElementById("moistureForm");
const result = document.getElementById("moistureResult");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(form).entries());
  result.innerHTML = `<p class="muted">Calculating forecast...</p>`;
  try {
    const prediction = await apiPost("/moisture/predict", payload);
    const waterStatus = prediction.soil_moisture < 45 ? "Low" : prediction.soil_moisture < 60 ? "Medium" : "Good";
    const action = prediction.irrigation === "Required"
      ? "Water your field tomorrow morning."
      : prediction.irrigation === "Monitor"
        ? "Check the field again tomorrow morning."
        : "No watering needed today.";
    result.innerHTML = `
      <div class="result">
        <h3>Water Status: ${waterStatus}</h3>
        <p><strong>Advice:</strong> ${action}</p>
        <p><strong>Recommended water:</strong> ${prediction.advisor.water_required_liters} liters</p>
        <p><strong>Best time:</strong> ${prediction.advisor.recommended_time}</p>
        <p><strong>Next check:</strong> After 24 hours</p>
        <p><strong>Crop advice:</strong> ${prediction.advisor.crop_specific_advice}</p>
        <p><strong>Growth stage:</strong> ${prediction.advisor.growth_stage}</p>
        <p><strong>Nutrient need:</strong> ${prediction.advisor.nutrient_need}</p>
        <p class="muted">${prediction.advisor.water_saving_tip}</p>
      </div>
    `;
  } catch (error) {
    result.innerHTML = `<p class="result">${error.message}</p>`;
  }
});

function currentPayload() {
  return Object.fromEntries(new FormData(form).entries());
}

document.getElementById("forecastButton").addEventListener("click", async () => {
  const target = document.getElementById("forecastResult");
  target.innerHTML = `<p class="muted">Forecasting disease risk...</p>`;
  try {
    const data = await apiPost("/forecast/disease", currentPayload());
    target.innerHTML = `
      <div class="table-wrap">
        <table>
          <thead><tr><th>Day</th><th>Risk</th><th>Disease Watch</th><th>Level</th></tr></thead>
          <tbody>
            ${data.forecast
              .map(
                (item) =>
                  `<tr><td>${item.label}</td><td>${item.probability}%</td><td>${item.likely_disease}</td><td><span class="badge ${severityClass(item.risk_level)}">${item.risk_level}</span></td></tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>
    `;
  } catch (error) {
    target.innerHTML = `<p class="result">${error.message}</p>`;
  }
});

document.getElementById("yieldButton").addEventListener("click", async () => {
  const target = document.getElementById("yieldResult");
  target.innerHTML = `<p class="muted">Predicting yield...</p>`;
  try {
    const payload = { ...currentPayload(), soil_moisture: 52, disease_count: 1 };
    const data = await apiPost("/yield/predict", payload);
    target.innerHTML = `
      <div class="result">
        <h3>${data.expected_yield} ${data.unit}</h3>
        <p><strong>Confidence:</strong> ${data.confidence}%</p>
        <p class="muted">Drivers: ${data.drivers.join(", ")}</p>
      </div>
    `;
  } catch (error) {
    target.innerHTML = `<p class="result">${error.message}</p>`;
  }
});
