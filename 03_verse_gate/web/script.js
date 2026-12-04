document.addEventListener("DOMContentLoaded", () => {
    const micBox = document.getElementById("phoneMicBox");
    const micLabel = document.getElementById("micLabel");
    const waveContainer = document.getElementById("waveContainer");
    const resultCard = document.getElementById("phoneResultCard");
    const streakDisplay = document.getElementById("phoneStreakDisplay");
    let isReciting = false;

    if (micBox) {
        micBox.addEventListener("click", () => {
            if (isReciting) return;
            isReciting = true;
            micLabel.textContent = "Listening to your voice...";
            waveContainer.classList.add("wave-active");

            setTimeout(() => {
                waveContainer.classList.remove("wave-active");
                micLabel.textContent = "✓ 96% Match! Recited Aloud";
                resultCard.style.opacity = "1";
                resultCard.innerHTML = "✨ Devotion Verified! Apps Unlocked for 24h (+30m wallet)";
                if (streakDisplay) streakDisplay.textContent = "8d 🔥";
                isReciting = false;
            }, 2500);
        });
    }
});