function showEventDetailsFromButton(btn) {
  const eventData = {
    id: btn.getAttribute("data-id"),
    name: btn.getAttribute("data-name"),
    description: btn.getAttribute("data-description"),
    category: { name: btn.getAttribute("data-category") },
    date: btn.getAttribute("data-date"),
    img: { url: btn.getAttribute("data-img") },
    location: btn.getAttribute("data-location"),
  };
  showEventDetails(eventData);
}

function showEventDetails(eventData) {
  const modal = document.getElementById("event-details");
  document.getElementById("event-img").src = eventData.img.url;
  document.getElementById("event-name").innerText = eventData.name;
  document.getElementById(
    "event-description"
  ).innerText = `Description: ${eventData.description}`;
  document.getElementById(
    "event-category"
  ).innerText = `Category: ${eventData.category.name}`;
  document.getElementById(
    "event-date-full"
  ).innerText = `Date: ${eventData.date}`;
  document.getElementById(
    "event-location"
  ).innerText = `Location: ${eventData.location}`;
  // Show modal with animation
  modal.classList.remove("hidden");
  setTimeout(() => {
    modal.classList.remove("opacity-0");
    modal.querySelector("div").classList.remove("scale-90");
    modal.querySelector("div").classList.add("scale-100");
    modal.classList.add("opacity-100");
  }, 10);
}

function closeEventDetails() {
  const modal = document.getElementById("event-details");
  modal.classList.remove("opacity-100");
  modal.classList.add("opacity-0");
  modal.querySelector("div").classList.remove("scale-100");
  modal.querySelector("div").classList.add("scale-90");
  setTimeout(() => {
    modal.classList.add("hidden");
  }, 300);
}

// Countdown timer that updates days, hours, minutes, and seconds
function startCountdown(targetDateStr) {
  const daysEl = document.getElementById("countdown-days");
  const hoursEl = document.getElementById("countdown-hours");
  const minutesEl = document.getElementById("countdown-minutes");
  const secondsEl = document.getElementById("countdown-seconds");
  const targetDate = new Date(targetDateStr);
  function updateCountdown() {
    const now = new Date();
    let diff = Math.floor((targetDate - now) / 1000);
    if (diff < 0) diff = 0;
    const days = Math.floor(diff / (24 * 3600));
    const hours = Math.floor((diff % (24 * 3600)) / 3600);
    const minutes = Math.floor((diff % 3600) / 60);
    const seconds = diff % 60;
    daysEl.innerText = days;
    hoursEl.innerText = hours;
    minutesEl.innerText = minutes;
    secondsEl.innerText = seconds;
    if (diff === 0) {
      clearInterval(interval);
    }
  }
  updateCountdown();
  const interval = setInterval(updateCountdown, 1000);
}
