const API_BASE = "http://127.0.0.1:5000/api";

async function apiGet(path) {
  const response = await fetch(`${API_BASE}${path}`);
  if (!response.ok) throw new Error(`GET ${path} failed`);
  return response.json();
}

async function apiPost(path, body, options = {}) {
  const init = {
    method: "POST",
    body: options.form ? body : JSON.stringify(body),
  };
  if (!options.form) init.headers = { "Content-Type": "application/json" };
  const response = await fetch(`${API_BASE}${path}`, init);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || `POST ${path} failed`);
  return data;
}

function severityClass(value) {
  return value || "Low";
}

function setText(id, value) {
  const element = document.getElementById(id);
  if (element) element.textContent = value;
}

function navActive() {
  const page = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav a").forEach((link) => {
    link.classList.toggle("active", link.getAttribute("href") === page);
  });
}

const translations = {
  en: {
    dashboardTitle: "\uD83C\uDF3E Welcome to AgriCrop",
    dashboardSubtitle: "Your smart farming assistant",
  },
  te: {
    dashboardTitle: "\uD83C\uDF3E AgriCrop\u0C15\u0C41 \u0C38\u0C4D\u0C35\u0C3E\u0C17\u0C24\u0C02",
    dashboardSubtitle: "\u0C2E\u0C40 \u0C38\u0C4D\u0C2E\u0C3E\u0C30\u0C4D\u0C1F\u0C4D \u0C35\u0C4D\u0C2F\u0C35\u0C38\u0C3E\u0C2F \u0C38\u0C39\u0C3E\u0C2F\u0C15\u0C41\u0C21\u0C41",
  },
  hi: {
    dashboardTitle: "\uD83C\uDF3E AgriCrop \u092E\u0947\u0902 \u0938\u094D\u0935\u093E\u0917\u0924 \u0939\u0948",
    dashboardSubtitle: "\u0906\u092A\u0915\u093E \u0938\u094D\u092E\u093E\u0930\u094D\u091F \u0916\u0947\u0924\u0940 \u0938\u0939\u093E\u092F\u0915",
  },
};

function applyLanguage(language) {
  const labels = translations[language] || translations.en;
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = labels[element.dataset.i18n] || element.textContent;
  });
  localStorage.setItem("agricrop-language", language);
}

document.addEventListener("DOMContentLoaded", navActive);
document.addEventListener("DOMContentLoaded", () => {
  const selector = document.getElementById("languageSelect");
  if (!selector) return;
  selector.value = localStorage.getItem("agricrop-language") || "en";
  applyLanguage(selector.value);
  selector.addEventListener("change", () => applyLanguage(selector.value));
});
