// ===============================
// DASHBOARD PAGE (USER)
// ===============================

/* ========================= */
/* THEME TOGGLE */
/* ========================= */

function toggleTheme() {
    document.body.classList.toggle("dark");

    const mode = document.body.classList.contains("dark")
        ? "dark"
        : "light";

    localStorage.setItem("theme", mode);
}

/* Load saved theme on page load */
(function () {
    const saved = localStorage.getItem("theme");
    if (saved === "dark") {
        document.body.classList.add("dark");
    }
})();

async function submitTicket() {
    const description = document.getElementById("description").value;
    const category = document.getElementById("category").value;
    const priority = document.getElementById("priority").value;

    if (!description) {
        alert("Enter ticket description");
        return;
    }

    // create ticket
    const ticket = await createTicket(description, category, priority);

    // get suggestions
    const suggestions = await getSuggestions(description);

    displaySuggestions(suggestions);
}


function displaySuggestions(suggestions) {
    const container = document.getElementById("suggestions");
    container.innerHTML = "";

    if (!suggestions || suggestions.length === 0) {
        container.innerHTML = "No suggestions found";
        return;
    }

    suggestions.forEach(s => {
        const div = document.createElement("div");
        div.className = "suggestion-card";
        div.innerHTML = `
            <p><b>Similar Issue:</b> ${s.similar_ticket}</p>
            <p><b>Resolution:</b> ${s.resolution}</p>
            <hr>
        `;
        container.appendChild(div);
    });
}


// ===============================
// ADMIN PAGE
// ===============================

async function loadTickets() {
    const tickets = await getAllTickets();
    const table = document.getElementById("ticketTable");

    if (!table) return;

    table.innerHTML = "";

    tickets.forEach(t => {
        const row = `
            <tr>
                <td>${t.ticket_id}</td>
                <td>${t.description}</td>
                <td>${t.status}</td>

                <td>
                    <select id="eng-${t.ticket_id}">
                        <option value="">Select Engineer</option>
                        <option value="1">Engineer 1</option>
                        <option value="2">Engineer 2</option>
                        <option value="3">Engineer 3</option>
                    </select>

                    <button onclick="assignUI(${t.ticket_id})">
                        Assign
                    </button>
                </td>

                <td>
                    <button onclick="resolveUI(${t.ticket_id})">Resolve</button>
                    <button onclick="escalateUI(${t.ticket_id})">Escalate</button>
                </td>
            </tr>
        `;

        table.innerHTML += row;
    });
}


async function resolveUI(ticketId) {
    const resolution = prompt("Enter resolution");

    if (!resolution) return;

    await submitResolution(ticketId, resolution);
    alert("Resolution added");
    loadTickets();
}


async function escalateUI(ticketId) {
    await escalateTicket(ticketId);
    alert("Ticket escalated");
    loadTickets();
}

async function assignUI(ticketId) {
    const engineerId = document.getElementById(`eng-${ticketId}`).value;

    if (!engineerId) {
        alert("Please select an engineer");
        return;
    }

    await assignTicket(ticketId, engineerId);

    alert("Ticket assigned successfully");
    loadTickets();
}

async function assignUI(ticketId) {
    const engineerId = document.getElementById(`eng-${ticketId}`).value;

    if (!engineerId) {
        alert("Select engineer");
        return;
    }

    await assignTicket(ticketId, engineerId);

    // EMAIL TRIGGER
    await sendEmailNotification(ticketId, "assigned");

    alert("Ticket assigned + email sent");
    loadTickets();
}

async function resolveUI(ticketId) {
    const resolution = prompt("Enter resolution");
    if (!resolution) return;

    await submitResolution(ticketId, resolution);

    // EMAIL TRIGGER
    await sendEmailNotification(ticketId, "resolved");

    alert("Resolved + email sent");
    loadTickets();
}

async function escalateUI(ticketId) {
    await escalateTicket(ticketId);

    // EMAIL TRIGGER
    await sendEmailNotification(ticketId, "escalated");

    alert("Escalated + email sent");
    loadTickets();
}

async function loadAnalyticsChart() {
    const data = await getAnalytics();

    const labels = Object.keys(data);
    const values = Object.values(data);

    const ctx = document.getElementById("ticketChart");

    new Chart(ctx, {
        type: "bar",
        data: {
            labels: labels,
            datasets: [{
                label: "Tickets by Category",
                data: values
            }]
        }
    });
}