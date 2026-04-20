let usageTrendChart = null;
let messageSplitChart = null;

async function fetchDashboardData(days) {
    const response = await fetch(`/api/admin/dashboard?days=${days}`);
    if (!response.ok) {
        throw new Error("Could not load dashboard data");
    }

    return response.json();
}

async function fetchConversation(userId) {
    const response = await fetch(`/api/admin/users/${encodeURIComponent(userId)}/conversation`);
    if (!response.ok) {
        throw new Error("Could not load conversation");
    }

    return response.json();
}

function updateSummary(summary) {
    document.getElementById("totalUsers").textContent = summary.total_users;
    document.getElementById("activeUsers").textContent = summary.active_users;
    document.getElementById("avgDailyMinutes").textContent = summary.avg_daily_minutes;
    document.getElementById("totalMessages").textContent = summary.total_messages;
}

function renderUserTable(rows) {
    const body = document.getElementById("userTableBody");
    body.innerHTML = "";

    for (const row of rows.slice(0, 8)) {
        const tr = document.createElement("tr");
        tr.innerHTML = `
      <td>${row.name}</td>
      <td>${row.level}</td>
      <td>${row.minutes}</td>
      <td>${row.messages}</td>
    `;
        body.appendChild(tr);
    }
}

function renderUsageTrend(trend) {
    const ctx = document.getElementById("usageTrendChart");
    const labels = trend.map((point) => point.date);
    const minutes = trend.map((point) => point.minutes);

    if (usageTrendChart) {
        usageTrendChart.destroy();
    }

    usageTrendChart = new Chart(ctx, {
        type: "line",
        data: {
            labels,
            datasets: [
                {
                    label: "Usage minutes",
                    data: minutes,
                    borderColor: "#0f7a6b",
                    backgroundColor: "rgba(15, 122, 107, 0.18)",
                    fill: true,
                    tension: 0.32,
                    pointRadius: 2,
                    pointHoverRadius: 4,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { display: false },
            },
            scales: {
                x: {
                    ticks: { maxTicksLimit: 7 },
                },
            },
        },
    });
}

function renderMessageSplit(trend) {
    const ctx = document.getElementById("messageSplitChart");
    const labels = trend.map((point) => point.date);
    const userMessages = trend.map((point) => point.user_messages);
    const botMessages = trend.map((point) => point.bot_messages);

    if (messageSplitChart) {
        messageSplitChart.destroy();
    }

    messageSplitChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels,
            datasets: [
                {
                    label: "User messages",
                    data: userMessages,
                    backgroundColor: "#d88a4f",
                    borderRadius: 4,
                },
                {
                    label: "Bot messages",
                    data: botMessages,
                    backgroundColor: "#286f86",
                    borderRadius: 4,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                x: {
                    stacked: true,
                    ticks: { maxTicksLimit: 6 },
                },
                y: {
                    stacked: true,
                },
            },
        },
    });
}

async function renderConversation(userId) {
    const payload = await fetchConversation(userId);
    const chatWindow = document.getElementById("chatWindow");
    chatWindow.innerHTML = "";

    for (const message of payload.messages) {
        const node = document.createElement("div");
        node.className = `msg ${message.speaker}`;
        node.innerHTML = `${message.text}<span class="msg-time">${message.timestamp}</span>`;
        chatWindow.appendChild(node);
    }

    chatWindow.scrollTop = chatWindow.scrollHeight;
}

function populateUserSelector(users, preferredUserId) {
    const selector = document.getElementById("conversationUser");
    selector.innerHTML = "";

    for (const user of users) {
        const option = document.createElement("option");
        option.value = user.id;
        option.textContent = `${user.name} (${user.level})`;
        selector.appendChild(option);
    }

    if (preferredUserId) {
        selector.value = preferredUserId;
    }
}

async function refreshDashboard() {
    const days = document.getElementById("daysFilter").value;

    try {
        const payload = await fetchDashboardData(days);
        updateSummary(payload.summary);
        renderUsageTrend(payload.daily_trend);
        renderMessageSplit(payload.daily_trend);
        renderUserTable(payload.user_breakdown);
        populateUserSelector(payload.users, payload.top_user_id);

        const selectedUser = document.getElementById("conversationUser").value;
        if (selectedUser) {
            await renderConversation(selectedUser);
        }
    } catch (error) {
        console.error(error);
    }
}

window.addEventListener("DOMContentLoaded", () => {
    document.getElementById("daysFilter").addEventListener("change", refreshDashboard);
    document.getElementById("conversationUser").addEventListener("change", (event) => {
        renderConversation(event.target.value).catch((error) => console.error(error));
    });

    refreshDashboard().catch((error) => console.error(error));
});
