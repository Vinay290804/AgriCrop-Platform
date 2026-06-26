async function loadMap() {
  const map = L.map("map").setView([17.385, 78.4867], 10);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: "&copy; OpenStreetMap contributors",
  }).addTo(map);

  const colors = { High: "#c24132", Medium: "#d9902f", Low: "#2f8f46" };
  const data = await apiGet("/hotspots");
  data.heatmap_points.forEach(([latitude, longitude, weight]) => {
    L.circle([latitude, longitude], {
      radius: 900 + weight * 1600,
      stroke: false,
      fillColor: weight > 0.75 ? "#c24132" : weight > 0.45 ? "#d9902f" : "#2f8f46",
      fillOpacity: 0.16,
    }).addTo(map);
  });
  data.hotspots.forEach((item) => {
    const [longitude, latitude] = item.location.coordinates;
    L.circleMarker([latitude, longitude], {
      radius: item.severity === "High" ? 14 : 10,
      color: colors[item.severity] || "#2f8f46",
      fillColor: colors[item.severity] || "#2f8f46",
      fillOpacity: 0.72,
    })
      .addTo(map)
      .bindPopup(
        `<strong>${item.farm_name}</strong><br>${item.crop_type}<br>${item.disease_name}<br>${item.severity} risk`
      );
  });

  document.getElementById("alertButton").addEventListener("click", async () => {
    const target = document.getElementById("nearbyAlert");
    target.innerHTML = `<p class="muted">Checking nearby outbreaks...</p>`;
    const alert = await apiGet("/outbreaks/alert?latitude=17.385&longitude=78.4867&radius_km=3");
    target.innerHTML = `
      <div class="result">
        <h3>${alert.alert ? "Alert Active" : "No Nearby Alert"}</h3>
        <p>${alert.message}</p>
      </div>
    `;
  });
}

loadMap().catch((error) => {
  document.getElementById("map").innerHTML = error.message;
});
