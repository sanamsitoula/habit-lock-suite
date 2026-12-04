document.addEventListener("DOMContentLoaded", () => {
    const opts = document.querySelectorAll(".quiz-opt");
    const result = document.getElementById("quizResult");

    opts.forEach(opt => {
        opt.addEventListener("click", () => {
            if (opt.dataset.correct === "true") {
                opt.classList.add("correct");
                result.style.opacity = "1";
                result.textContent = "✓ Correct! Score: 3/3. Pomodoro screen time granted (+25m)!";
                result.style.color = "#10B981";
            } else {
                opt.style.background = "rgba(239, 68, 68, 0.3)";
                result.style.opacity = "1";
                result.textContent = "Incorrect. Review notes and retry!";
                result.style.color = "#EF4444";
            }
        });
    });
});