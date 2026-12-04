document.addEventListener("DOMContentLoaded", () => {
    const dialog = document.getElementById("bouncerDialog");
    const bribeBtn = document.getElementById("btnBribe");
    const windBtn = document.getElementById("btnWinddown");

    if (bribeBtn) {
        bribeBtn.addEventListener("click", () => {
            dialog.innerHTML = "🕶️ <em>\"Bribe accepted: 30 squats verified on camera. You get 10 minutes. Don't push your luck.\"</em>";
            dialog.style.borderColor = "#22C55E";
        });
    }
    if (windBtn) {
        windBtn.addEventListener("click", () => {
            dialog.innerHTML = "🧘 <em>\"Wind-down journal started. Screen dimming to 10%... Sleep well.\"</em>";
            dialog.style.borderColor = "#A78BFA";
        });
    }
});