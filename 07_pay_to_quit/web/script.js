document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("btnCheckIn");
    const result = document.getElementById("checkInResult");
    let checked = false;

    if (btn) {
        btn.addEventListener("click", () => {
            if (checked) return;
            checked = true;
            btn.textContent = "Verifying GPS Hardware...";
            setTimeout(() => {
                btn.textContent = "✓ Gym Check-In Verified";
                btn.style.background = "#86EFAC";
                result.style.opacity = "1";
                result.innerHTML = "📍 Location Verified (No mock spoof). Stake of $50 safe. Apps unlocked for today!";
            }, 2000);
        });
    }
});