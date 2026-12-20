document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.getElementById("menuToggle");
  const sidebar = document.getElementById("sidebar");
  if (toggle && sidebar) toggle.addEventListener("click", () => sidebar.classList.toggle("open"));

  document.querySelectorAll(".demo-account").forEach(button => {
    button.addEventListener("click", () => {
      const email = document.querySelector('input[name="email"]');
      const password = document.querySelector('input[name="password"]');
      if (email && password) {
        email.value = button.dataset.email;
        password.value = button.dataset.password;
        email.focus();
      }
    });
  });
});

function showDemoNotice() {
  alert("Microsoft Teams integration is simulated in this prototype. Official Microsoft 365 permissions and API access would be required for a real connection.");
}


// Live Pakistan Standard Time clock (keeps the portal clock accurate without refreshing).
(function initPortalClock() {
  const timeNode = document.getElementById("portalClockTime");
  const dateNode = document.getElementById("portalClockDate");
  if (!timeNode || !dateNode) return;
  const optionsTime = { timeZone: "Asia/Karachi", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: true };
  const optionsDate = { timeZone: "Asia/Karachi", weekday: "long", day: "2-digit", month: "long", year: "numeric" };
  const update = () => {
    const now = new Date();
    timeNode.textContent = new Intl.DateTimeFormat("en-PK", optionsTime).format(now);
    dateNode.textContent = new Intl.DateTimeFormat("en-PK", optionsDate).format(now) + " · Pakistan time";
  };
  update();
  window.setInterval(update, 1000);
})();
