let guideData = {};

async function loadGuide() {
  const data = await apiGet("/crop-library");
  guideData = data.crops;
  const select = document.getElementById("cropSelect");
  select.innerHTML = Object.keys(guideData).sort().map((crop) => `<option>${crop}</option>`).join("");
  select.addEventListener("change", renderGuide);
  renderGuide();
}

function renderGuide() {
  const crop = document.getElementById("cropSelect").value;
  const target = document.getElementById("guideList");
  const item = guideData[crop];
  if (!item) return;
  target.innerHTML = `
    <article class="card">
      <div class="section-title"><h3>${item.icon || ""} ${crop} Growth Stage</h3></div>
      <p><strong>Current stage:</strong> ${item.current_stage}</p>
      <p><strong>Water advice:</strong> ${item.water_advice}</p>
      <p><strong>Nutrient need:</strong> ${item.nutrient_need}</p>
      <p><strong>Stages:</strong> ${item.stages.join(", ")}</p>
    </article>
    <article class="card">
      <div class="section-title"><h3>Common Diseases</h3></div>
      <p>${item.diseases.join(", ")}</p>
      <div class="section-title"><h3>Common Pests</h3></div>
      <p>${item.pests.join(", ")}</p>
      <div class="section-title"><h3>Recommended Fertilizers</h3></div>
      <p>${item.fertilizers.join(", ")}</p>
    </article>
    <article class="card">
      <div class="section-title"><h3>This Month</h3></div>
      <ul>${item.calendar.map((task) => `<li>${task}</li>`).join("")}</ul>
    </article>
  `;
}

loadGuide().catch((error) => {
  document.getElementById("guideList").innerHTML = `<p class="card">${error.message}</p>`;
});
