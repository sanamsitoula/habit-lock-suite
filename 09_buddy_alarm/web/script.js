document.addEventListener("DOMContentLoaded", () => {
    const btnSelfie = document.getElementById("btnSelfie");
    const faceIcon = document.getElementById("faceIcon");
    const eyeMeter = document.getElementById("eyeMeter");
    const myBadge = document.getElementById("myBadge");
    const unlockStatus = document.getElementById("unlockStatus");
    const alarmBanner = document.querySelector(".alarm-banner");

    let isVerified = false;

    if (btnSelfie) {
        btnSelfie.addEventListener("click", () => {
            if (isVerified) return;

            btnSelfie.disabled = true;
            btnSelfie.textContent = "🔍 Detecting Facial Landmarks...";
            btnSelfie.style.background = "#FDBA74";
            btnSelfie.style.color = "#0A0812";

            setTimeout(() => {
                faceIcon.textContent = "👀";
                eyeMeter.textContent = "0.68 (Opening Eyes...)";
                eyeMeter.style.color = "#F97316";

                setTimeout(() => {
                    isVerified = true;
                    faceIcon.textContent = "😃";
                    eyeMeter.textContent = "0.94 (Eyes Wide Open ✅)";
                    eyeMeter.style.color = "#22C55E";

                    myBadge.className = "squad-badge badge-awake";
                    myBadge.textContent = "Awake 6:02 AM";

                    if (alarmBanner) {
                        alarmBanner.innerHTML = "<span class='alarm-tag' style='color:#22C55E;'>✅ ALARM SILENCED</span><span style='font-size:11px; color:#22C55E;'>Squad Notified</span>";
                        alarmBanner.style.background = "rgba(34, 197, 94, 0.15)";
                        alarmBanner.style.borderColor = "rgba(34, 197, 94, 0.3)";
                    }

                    btnSelfie.textContent = "✅ Selfie Verified · Phone Unlocked";
                    btnSelfie.style.background = "#22C55E";
                    btnSelfie.style.color = "#0A0812";

                    unlockStatus.style.opacity = "1";
                    unlockStatus.textContent = "🎉 Apps unlocked for today. Have an active morning!";
                }, 1200);
            }, 800);
        });
    }
});
