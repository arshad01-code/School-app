document.addEventListener("DOMContentLoaded", () => {
    initializeApplication();
});

function initializeApplication() {
    initializeIcons();
    checkBackendHealth();
}

function initializeIcons() {
    if (window.lucide) {
        lucide.createIcons();
    }
}

async function checkBackendHealth() {
    const statusElement = document.getElementById("backend-status");

    if (!statusElement) {
        return;
    }

    try {
        const response = await fetch("/api/health");
        const data = await response.json();

        statusElement.textContent =
            `Backend Status: ${data.status.toUpperCase()} ✅`;

    } catch (error) {
        statusElement.textContent = "Backend Offline ❌";
        console.error("Health check failed:", error);
    }
}