/** @odoo-module **/

const THEMES = [
    { id: "dark", label: "🌙 داكن فاخر" },
    { id: "rtl", label: "🇸🇦 عربي RTL" },
    { id: "restaurant", label: "🍽️ مطعم" },
    { id: "ios", label: "🍎 iOS بسيط" },
];

const STORAGE_KEY = "nexa_pos_theme";

function applyTheme(themeId) {
    const valid = THEMES.some((t) => t.id === themeId) ? themeId : "dark";
    document.documentElement.setAttribute("data-nexa-theme", valid);
    if (valid === "rtl") {
        document.documentElement.setAttribute("data-nexa-dir", "rtl");
    } else {
        document.documentElement.removeAttribute("data-nexa-dir");
    }
    try {
        localStorage.setItem(STORAGE_KEY, valid);
    } catch (e) {}

    document.querySelectorAll(".nexa-theme-pill").forEach((btn) => {
        btn.classList.toggle("active", btn.dataset.theme === valid);
    });
}

function mountSwitcher() {
    if (document.getElementById("nexaThemeSwitcher")) {
        return;
    }
    const bar = document.createElement("div");
    bar.id = "nexaThemeSwitcher";
    bar.className = "nexa-theme-switcher";

    const current = (() => {
        try {
            return localStorage.getItem(STORAGE_KEY) || "dark";
        } catch (e) {
            return "dark";
        }
    })();

    THEMES.forEach((t) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "nexa-theme-pill" + (t.id === current ? " active" : "");
        btn.dataset.theme = t.id;
        btn.textContent = t.label;
        btn.addEventListener("click", (ev) => {
            ev.stopPropagation();
            applyTheme(t.id);
        });
        bar.appendChild(btn);
    });

    document.body.appendChild(bar);
    bar.style.display = "none";
    applyTheme(current);
}

// Mount reliably once DOM is ready
if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => setTimeout(mountSwitcher, 400));
} else {
    setTimeout(mountSwitcher, 400);
}
// Safety re-check for SPA navigation inside POS
setInterval(() => {
    if (!document.getElementById("nexaThemeSwitcher") && document.querySelector(".pos")) {
        mountSwitcher();
    }
}, 2000);
