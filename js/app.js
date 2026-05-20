// Main App Logic & UI Navigation

let userName = "";
let userClass = "";
let currentLevel = "easy";
let currentModule = "";

function showScreen(id) {
    document.querySelectorAll(".screen").forEach(s => s.classList.remove("active"));
    document.getElementById(id).classList.add("active");
    if (typeof stopTimer === "function") stopTimer();
}

function saveUser() {
    let name = document.getElementById("user-name").value.trim();
    let cls = document.getElementById("user-class").value;

    if (!name || !cls) {
        document.getElementById("user-error").textContent = "Please fill all fields.";
        return;
    }

    userName = name;
    userClass = cls;

    document.getElementById("greeting").textContent = "Hi " + name + "!";
    showScreen("screen-modules");
}

function setLevel(level, module) {
    currentLevel = level;

    if (module === "m1") {
        ["easy", "medium", "hard"].forEach(l => {
            document.getElementById("m1-"+l).classList.toggle("active", l === level);
        });
    } else {
        ["easy", "medium", "hard"].forEach(l => {
            document.getElementById("m2-"+l).classList.toggle("active", l === level);
        });
    }
}

function openModule(num) {
    currentModule = (num === 1) ? "m1" : "m2";
    showScreen("screen-" + currentModule);
}

document.addEventListener("DOMContentLoaded", () => {
    // Back buttons
    document.querySelectorAll(".btn-back").forEach(btn => {
        btn.addEventListener("click", () => {
            const target = btn.dataset.target;
            if (typeof stopTimer === "function") stopTimer();
            if (target === "welcome") { showScreen("screen-welcome"); return; }
            if (target === "user") { showScreen("screen-user"); return; }
            if (target === "modules") { showScreen("screen-modules"); return; }
            showScreen("screen-modules");
        });
    });

    // Continue button
    const btnContinue = document.getElementById("loader-continue");
    if (btnContinue) {
        btnContinue.addEventListener("click", () => showScreen("screen-user"));
    }

    // Splash
    function showSplash() {
        const visited = sessionStorage.getItem("splashVisited") === "1";

        if (visited) {
            showScreen("screen-user");
            return;
        }

        setTimeout(() => {
            sessionStorage.setItem("splashVisited", "1");
            showScreen("screen-user");
        }, 2000);
    }

    showSplash();
});
