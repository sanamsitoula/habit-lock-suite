// HydroLock Interactive Web Experience
document.addEventListener("DOMContentLoaded", () => {
    // 1. Water Bottle Simulator State
    let currentMl = 1500;
    const goalMl = 2500;
    let isThirsty = false;

    const liquidWave = document.getElementById("liquidWave");
    const bottleMlDisplay = document.getElementById("bottleMlDisplay");
    const bottlePercentDisplay = document.getElementById("bottlePercentDisplay");
    const btnSimDrink = document.getElementById("btnSimDrink");
    const btnSimToggleLock = document.getElementById("btnSimToggleLock");
    const thirstTitle = document.getElementById("thirstTitle");
    const thirstSubtitle = document.getElementById("thirstSubtitle");
    const simThirstCard = document.getElementById("simThirstCard");
    const simToast = document.getElementById("simToast");

    function updateBottleUi() {
        const percent = Math.min(100, Math.round((currentMl / goalMl) * 100));
        if (liquidWave) liquidWave.style.height = `${percent}%`;
        if (bottleMlDisplay) bottleMlDisplay.textContent = `${currentMl.toLocaleString()} ml`;
        if (bottlePercentDisplay) bottlePercentDisplay.textContent = `${percent}% of ${goalMl.toLocaleString()} ml`;

        if (isThirsty) {
            if (thirstTitle) thirstTitle.textContent = "Status: Overdue! Apps Locked 🛑";
            if (thirstSubtitle) thirstSubtitle.textContent = "Take photo of water bottle to unlock";
            if (simThirstCard) {
                simThirstCard.style.borderColor = "#EF4444";
                simThirstCard.style.background = "rgba(239, 68, 68, 0.1)";
            }
        } else {
            if (thirstTitle) thirstTitle.textContent = "Status: Well Hydrated 💧";
            if (thirstSubtitle) thirstSubtitle.textContent = "Next sip in 42 minutes";
            if (simThirstCard) {
                simThirstCard.style.borderColor = "rgba(6, 182, 212, 0.2)";
                simThirstCard.style.background = "rgba(255, 255, 255, 0.04)";
            }
        }
    }

    function showToast(msg) {
        if (!simToast) return;
        simToast.textContent = msg;
        simToast.style.opacity = "1";
        setTimeout(() => { simToast.style.opacity = "0"; }, 3000);
    }

    if (btnSimDrink) {
        btnSimDrink.addEventListener("click", () => {
            currentMl = Math.min(3000, currentMl + 250);
            isThirsty = false;
            updateBottleUi();
            showToast("✓ Verified with 2 photos! +250ml logged. Apps unlocked.");
        });
    }

    if (btnSimToggleLock) {
        btnSimToggleLock.addEventListener("click", () => {
            isThirsty = true;
            updateBottleUi();
            showToast("Missed reminder! Shield overlay activated on Instagram & TikTok.");
        });
    }

    // 2. Goal Calculator Logic
    const inputWeight = document.getElementById("inputWeight");
    const selectActivity = document.getElementById("selectActivity");
    const selectClimate = document.getElementById("selectClimate");
    const calcTargetMl = document.getElementById("calcTargetMl");

    function recalculateGoal() {
        const weight = parseInt(inputWeight?.value || "70", 10);
        let base = weight * 35;
        const act = selectActivity?.value || "moderate";
        if (act === "high") base += 600;
        else if (act === "moderate") base += 350;

        const clim = selectClimate?.value || "normal";
        if (clim === "hot") base += 300;

        const target = Math.min(4000, Math.max(1500, base));
        if (calcTargetMl) {
            calcTargetMl.textContent = `${target.toLocaleString()} ml`;
        }
    }

    [inputWeight, selectActivity, selectClimate].forEach(el => {
        el?.addEventListener("input", recalculateGoal);
        el?.addEventListener("change", recalculateGoal);
    });

    updateBottleUi();
    recalculateGoal();
});
