async function loadDashboard() {
  const summary = await apiGet("/summary");
  const farms = await apiGet("/farm");
  renderFieldSelector(farms.farms, summary.field_advice || [], summary.farm_health_scores || []);
  renderTodayTasks(summary.today_tasks || []);
  renderCalendar(summary.crop_calendar || []);
  renderFieldComparison(summary.field_advice || []);
  renderDiseaseTimeline(summary.reports || []);
  renderAlerts(summary);
  renderCharts(summary);
}

function renderFieldSelector(farms, adviceItems, healthScores) {
  const select = document.getElementById("fieldSelect");
  const summary = document.getElementById("fieldSummary");
  if (!select || !summary || !farms.length) return;

  select.innerHTML = farms.map((farm) => `<option value="${farm._id}">${farm.farm_name}</option>`).join("");

  function updateSummary() {
    const farm = farms.find((item) => item._id === select.value) || farms[0];
    const advice = adviceItems.find((item) => item.farm_id === farm._id) || {};
    const health = healthScores.find((item) => item.farm_id === farm._id) || {};
    summary.innerHTML = `
      <span>Field Name: ${farm.farm_name}</span>
      <span>Crop: ${farm.crop_type}</span>
      <span>Area: ${farm.area} Acres</span>
      <span>Stage: ${advice.growth_stage || "Monitoring"}</span>
      <span>Water: ${advice.water_advice || "Check tomorrow"}</span>
      <span>Nutrient: ${advice.nutrient_need || "Balanced fertilizer"}</span>
    `;
    setText("farmHealthScore", `${health.overall_score || advice.health_score || 85} / 100`);
    setText("farmHealthLabel", health.status || advice.health_label || "Healthy");
    setText("cropHealth", (health.overall_score || 85) >= 75 ? "Healthy" : "Check needed");
    setText("waterRequirement", advice.water_advice || "Check tomorrow");
    setText("diseaseRisk", health.disease_risk > 30 ? "High" : health.disease_risk > 10 ? "Medium" : "Low");
  }

  select.addEventListener("change", updateSummary);
  updateSummary();
}

function renderTodayTasks(tasks) {
  const target = document.getElementById("todayTaskList");
  target.innerHTML = (tasks.length ? tasks : ["Check crop leaves", "Review water need", "Watch weather update"])
    .map((task) => `<li><strong>${task}</strong><br><span class="muted">Do this today</span></li>`)
    .join("");
}

function renderCalendar(items) {
  const target = document.getElementById("cropCalendar");
  target.innerHTML = (items.length ? items : [{ field_name: "Main Field", task: "Crop inspection" }])
    .map((item, index) => `<li><strong>Day ${index + 1}: ${item.task}</strong><br><span class="muted">${item.field_name}</span></li>`)
    .join("");
}

function renderFieldComparison(fields) {
  const target = document.getElementById("fieldComparison");
  target.innerHTML = fields
    .map(
      (field) => `
        <article class="card stat">
          <span>${field.icon || ""} ${field.field_name}</span>
          <strong>${field.health_score}%</strong>
          <small>${field.crop_type} · ${field.growth_stage}</small>
        </article>
      `
    )
    .join("");
}

function renderDiseaseTimeline(reports) {
  const target = document.getElementById("diseaseTimeline");
  const entries = reports.length
    ? reports.map((report) => ({
        title: report.severity === "High" ? `Warning: ${report.disease_name}` : report.disease_name,
        detail: `${report.disease_stage || "Checked"} · ${new Date(report.created_at).toLocaleDateString()}`,
        healthy: report.severity === "Low",
      }))
    : [{ title: "Healthy", detail: "No disease detected", healthy: true }];
  target.innerHTML = entries
    .map((entry) => `<div class="timeline-item ${entry.healthy ? "ok" : ""}"><strong>${entry.title}</strong><span>${entry.detail}</span></div>`)
    .join("");
}

function renderAlerts(summary) {
  const alerts = document.getElementById("alerts");
  const smartAlerts = [
    { type: "Rain Expected Tomorrow", message: "Delay fungicide spray if rain starts." },
    ...(summary.alerts || []),
  ];
  alerts.innerHTML = smartAlerts
    .map((alert) => `<li><strong>${alert.type}</strong><br><span class="muted">${alert.message}</span></li>`)
    .join("");

  const predictions = document.getElementById("outbreakPredictions");
  predictions.innerHTML = (summary.predictive_outbreaks || [])
    .map(
      (item) =>
        `<li><strong>${item.district}: ${item.disease}</strong><br><span class="muted">${item.probability}% chance, ${item.risk_level} risk</span></li>`
    )
    .join("");
}

function renderCharts(summary) {
  const canvas = document.getElementById("moistureChart");
  if (!canvas || typeof Chart === "undefined") return;
  new Chart(canvas, {
    type: "line",
    data: {
      labels: summary.moisture_predictions.map((item) => new Date(item.timestamp).toLocaleTimeString()),
      datasets: [
        {
          label: "Water level",
          data: summary.moisture_predictions.map((item) => item.soil_moisture),
          borderColor: "#2f6f8f",
          backgroundColor: "rgba(47, 111, 143, 0.12)",
          fill: true,
          tension: 0.3,
        },
      ],
    },
    options: { responsive: true },
  });
}

loadDashboard().catch((error) => {
  document.querySelector(".main").insertAdjacentHTML("afterbegin", `<p class="card">${error.message}</p>`);
});
