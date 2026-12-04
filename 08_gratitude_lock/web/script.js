document.addEventListener("DOMContentLoaded", () => {
    const btn = document.getElementById("btnBloom");
    const garden = document.getElementById("gardenDisplay");

    if (btn) {
        btn.addEventListener("click", () => {
            btn.textContent = "🌸 Garden Bloomed!";
            btn.style.background = "#86EFAC";
            btn.style.color = "#0B0F17";
            garden.style.opacity = "1";
            garden.innerHTML = "🌸 🌷 🌺 🌻 🌿<br><span style='font-size:12px; color:#86EFAC;'>3 Good Things Logged · Apps Unlocked for 24h!</span>";
        });
    }
});