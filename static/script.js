document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("searchForm");
  const loader = document.getElementById("loader");
  const toggle = document.getElementById("darkToggle");
  const body = document.body;

  // Loader on submit
  if (form) {
    form.addEventListener("submit", () => {
      loader.classList.remove("d-none");
    });
  }

  // Dark mode persistence
  if (localStorage.getItem("theme") === "dark") {
    body.classList.add("dark-mode");
    body.classList.remove("light-mode");
  }

  if (toggle) {
    toggle.addEventListener("click", () => {
      body.classList.toggle("dark-mode");
      body.classList.toggle("light-mode");
      localStorage.setItem("theme", body.classList.contains("dark-mode") ? "dark" : "light");
    });
  }
});
