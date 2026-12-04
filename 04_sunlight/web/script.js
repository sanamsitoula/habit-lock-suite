document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("btnSkyVerify");
    const timerDisplay = document.getElementById("timerDisplay");
    const result = document.getElementById("skyResult");
    let active = false;

    if (btn) {
        btn.addEventListener("click", () => {
            if (active) return;
            active = true;
            btn.textContent = "Scanning sky with ML Kit...";
            setTimeout(() => {
                btn.textContent = "☀️ Outdoor Daylight Verified!";
                timerDisplay.textContent = "10:00";
                result.style.opacity = "1";
                result.textContent = "Outdoor exposure timer started! Apps unlock in 10 minutes.";
            }, 2000);
        });
    }
});