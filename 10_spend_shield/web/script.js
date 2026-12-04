document.addEventListener("DOMContentLoaded", () => {
    const timerDisplay = document.getElementById("timerDisplay");
    const btnWishlist = document.getElementById("btnWishlist");
    const btnFastForward = document.getElementById("btnFastForward");
    const simFeedback = document.getElementById("simFeedback");
    const shieldBadge = document.querySelector(".shield-badge");

    let seconds = 45;
    let timerInterval = null;

    function updateDisplay() {
        if (seconds <= 0) {
            timerDisplay.textContent = "00:00";
            clearInterval(timerInterval);
            timerDisplay.style.color = "#2DD4BF";
            if (shieldBadge) {
                shieldBadge.innerHTML = "<span style='color:#2DD4BF;'>✅ MINDFUL PAUSE COMPLETE</span><span>UNLOCKED</span>";
                shieldBadge.style.background = "rgba(45, 212, 191, 0.15)";
                shieldBadge.style.borderColor = "rgba(45, 212, 191, 0.3)";
            }
            simFeedback.style.opacity = "1";
            simFeedback.textContent = "🔓 Amazon unlocked for 10 mindful minutes. Spend intentionally!";
            btnFastForward.textContent = "✅ Cooldown Finished";
            btnFastForward.disabled = true;
            return;
        }
        const m = Math.floor(seconds / 60);
        const s = seconds % 60;
        timerDisplay.textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
    }

    // Auto decrement timer
    timerInterval = setInterval(() => {
        if (seconds > 0) {
            seconds--;
            updateDisplay();
        }
    }, 1000);

    if (btnFastForward) {
        btnFastForward.addEventListener("click", () => {
            seconds = 0;
            updateDisplay();
        });
    }

    if (btnWishlist) {
        btnWishlist.addEventListener("click", () => {
            clearInterval(timerInterval);
            btnWishlist.disabled = true;
            btnWishlist.textContent = "📁 Stored in 7-Day Quarantine Vault";
            btnWishlist.style.background = "rgba(245, 158, 11, 0.2)";
            btnWishlist.style.borderColor = "#F59E0B";
            btnWishlist.style.color = "#FCD34D";

            timerDisplay.textContent = "SAVED!";
            timerDisplay.style.color = "#FCD34D";

            simFeedback.style.opacity = "1";
            simFeedback.style.color = "#FCD34D";
            simFeedback.textContent = "🎉 $120 saved & 6.0 hours of life preserved! Amazon closed.";
        });
    }
});
