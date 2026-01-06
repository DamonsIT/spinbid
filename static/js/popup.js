function showWinPopup(color, message, animation) {
    const popup = document.getElementById("win-popup");
    popup.style.background = color;

    // -----------------------------
    // RANDOM ANNOUNCER HYPE LINES
    // -----------------------------
    const announcerLines = [
        "Let’s gooooo!",
        "We have a winner!",
        "Big hit!",
        "Boom! That’s a W!"
    ];
    const randomLine = announcerLines[Math.floor(Math.random() * announcerLines.length)];

    // Combine your custom message + announcer hype
    popup.innerText = `${message}\n${randomLine}`;

    // -----------------------------
    // PLAYER CELEBRATION ANIMATION
    // -----------------------------
    popup.classList.add("player-celebration");

    // -----------------------------
    // CONFETTI ANIMATION
    // -----------------------------
    const confettiPieces = popup.querySelectorAll(".confetti");
    confettiPieces.forEach((piece, i) => {
        piece.style.position = "absolute";
        piece.style.width = "10px";
        piece.style.height = "10px";
        piece.style.background = "white";
        piece.style.left = Math.random() * 100 + "%";
        piece.style.animation = `confetti 1.5s ease-out ${i * 0.1}s`;
    });

    // -----------------------------
    // CROWD CHEER SOUND
    // -----------------------------
    const cheer = document.getElementById("cheer-sound");
    if (cheer) {
        cheer.currentTime = 0;
        cheer.volume = 1.0;
        cheer.play();
    }

    // -----------------------------
    // ANNOUNCER VOICE SOUND
    // -----------------------------
    const announcer = document.getElementById("announcer-sound");
    if (announcer) {
        announcer.currentTime = 0;
        announcer.volume = 1.0;
        announcer.play();
    }

    // -----------------------------
    // SHOW POPUP
    // -----------------------------
    popup.style.display = "block";

    // -----------------------------
    // HIDE AFTER ANIMATION
    // -----------------------------
    setTimeout(() => {
        popup.style.display = "none";
        popup.classList.remove("player-celebration");
    }, 3500);
}
