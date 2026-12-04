/**
 * Unlock Web Simulation & Interactive Logic
 */

document.addEventListener("DOMContentLoaded", () => {
    // 1. Interactive iPhone Simulator State
    let walletMinutes = 15;
    let streakDays = 4;
    const walletEl = document.getElementById("phoneWalletMinutes");
    const progressEl = document.getElementById("phoneProgressFill");
    const noticeEl = document.getElementById("phoneNotice");
    const streakEl = document.getElementById("phoneStreakDisplay");

    window.simulateMission = function(type, reward) {
        walletMinutes += reward;
        streakDays++;
        
        walletEl.textContent = walletMinutes;
        streakEl.textContent = `${streakDays}d 🔥`;
        
        const pct = Math.min(100, Math.round((walletMinutes / 60) * 100));
        progressEl.style.width = `${pct}%`;
        
        const labels = {
            squats: "Completed 20 Squats! +15m earned.",
            steps: "Completed 500 Steps! +10m earned.",
            breathe: "Completed 2-min Breath! +5m earned.",
            read: "Completed 5-min Reading! +10m earned."
        };

        noticeEl.textContent = labels[type] || `+${reward}m credited to wallet!`;
        noticeEl.style.color = "#22C55E";

        setTimeout(() => {
            noticeEl.textContent = "Tap any mission above to test the time wallet!";
            noticeEl.style.color = "#94A3B8";
        }, 3500);
    };

    // 2. Doomscroll Savings Calculator
    const slider = document.getElementById("hoursSlider");
    const hoursLabel = document.getElementById("hoursLabel");
    const annualHoursEl = document.getElementById("annualHoursSaved");
    const annualSquatsEl = document.getElementById("annualSquats");
    const annualBooksEl = document.getElementById("annualBooks");

    function updateCalculator() {
        if (!slider) return;
        const currentHours = parseFloat(slider.value);
        hoursLabel.textContent = `${currentHours} hours / day`;

        // Assuming Unlock cuts 50% of mindless scrolling
        const savedHoursPerDay = currentHours * 0.5;
        const annualSaved = Math.round(savedHoursPerDay * 365);
        const squats = Math.round(savedHoursPerDay * 20 * 365 / 2); // ~10 squats per saved hour ratio
        const books = Math.round(annualSaved / 20); // 20 hours per book

        annualHoursEl.textContent = `${annualSaved.toLocaleString()} hrs`;
        annualSquatsEl.textContent = `${squats.toLocaleString()}`;
        annualBooksEl.textContent = `${books} books`;
    }

    if (slider) {
        slider.addEventListener("input", updateCalculator);
        updateCalculator();
    }
});
