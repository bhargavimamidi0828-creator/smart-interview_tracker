// DARK MODE
function toggleDark() {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        localStorage.setItem("theme", "dark");
    } else {
        localStorage.setItem("theme", "light");
    }
}

// LOAD SETTINGS
window.onload = function () {
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark");
    }

    showGreeting();
    showReminder();
};

// GREETING
function showGreeting() {
    let h = new Date().getHours();
    let msg = (h < 12) ? "Good Morning ☀️" :
              (h < 18) ? "Good Afternoon 🌤️" :
                         "Good Evening 🌙";

    let g = document.getElementById("greeting");
    if (g) g.innerText = msg;
}

// REMINDER
function showReminder() {
    setTimeout(() => {
        alert("📚 Update your study progress!");
    }, 4000);
}

// FORM VALIDATION
function validateForm() {
    let q = document.querySelector("input[name='questions']").value;
    let t = document.querySelector("input[name='time']").value;

    if (q <= 0 || t <= 0) {
        alert("Values must be > 0");
        return false;
    }
    return true;
}