function spinWheel(callback) {
    const wheel = document.getElementById("spin-wheel");
    wheel.style.transition = "transform 4s ease-out";

    const randomRotation = 360 * 5 + Math.floor(Math.random() * 360);
    wheel.style.transform = `rotate(${randomRotation}deg)`;

    setTimeout(() => {
        callback();
    }, 4200);
}
