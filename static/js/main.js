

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


window.addEventListener("load", () => {
    const roleShimmer = document.getElementById("role-shimmer");
    const roleContent = document.getElementById("role-content");

    if (roleShimmer && roleContent) {
        setTimeout(() => {
            roleShimmer.style.display = "none";
            roleContent.style.display = "block";
        }, 600);
    }

    const detailShimmer = document.getElementById("detail-shimmer");
    const detailContent = document.getElementById("detail-content");

    if (detailShimmer && detailContent) {
        setTimeout(() => {
            detailShimmer.style.display = "none";
            detailContent.style.display = "block";
        }, 600);
    }
});


// Readiness ring animation safety
document.addEventListener("DOMContentLoaded", () => {
    const ring = document.querySelector(".readiness-ring");
    if (ring) {
        ring.style.animation = "none";
        ring.offsetHeight; // force reflow
        ring.style.animation = null;
    }
});

