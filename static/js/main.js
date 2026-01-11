

// new code//

document.addEventListener("DOMContentLoaded", () => {
    /* Fade-in animation */
    document.querySelectorAll(".fade-in").forEach((el, i) => {
        el.style.animationDelay = `${i * 0.15}s`;
        el.classList.add("fade-visible");
    });

    /* Theme toggle */
    const themeToggle = document.getElementById("theme-toggle");
    const currentTheme = localStorage.getItem("theme");

    if (currentTheme === "light") {
        document.body.classList.add("light-theme");
    }

    themeToggle?.addEventListener("click", () => {
        document.body.classList.toggle("light-theme");
        localStorage.setItem(
            "theme",
            document.body.classList.contains("light-theme") ? "light" : "dark"
        );
    });

    /* Mobile navbar toggle */
    const burger = document.getElementById("burger");
    const navLinks = document.getElementById("nav-links");

    burger?.addEventListener("click", () => {
        navLinks.classList.toggle("nav-active");
    });
});
