const BASE_URL = "http://localhost:8000";   // change if needed


// ===============================
// AUTH
// ===============================
async function loginUser(email, password) {
    const res = await fetch(`${BASE_URL}/login`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ email, password })
    });

    return res.json();
}


// ===============================
// USER TICKET
// ===============================
async function createTicket(description, category, priority) {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/tickets`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({
            description,
            category,
            priority
        })
    });

    return res.json();
}


async function getSuggestions(description) {
    const res = await fetch(`${BASE_URL}/recommend`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ description })
    });

    return res.json();
}


async function markResolved(ticketId) {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/resolve_ticket`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({ ticket_id: ticketId })
    });

    return res.json();
}


// ===============================
// ADMIN
// ===============================
async function getAllTickets() {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/admin/tickets`, {
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    return res.json();
}


async function submitResolution(ticketId, resolutionText) {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/admin/add_resolution`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({
            ticket_id: ticketId,
            resolution_text: resolutionText
        })
    });

    return res.json();
}


async function escalateTicket(ticketId) {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/admin/escalate`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({ ticket_id: ticketId })
    });

    return res.json();
}


async function assignTicket(ticketId, engineerId) {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/admin/assign_ticket`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({
            ticket_id: ticketId,
            engineer_id: engineerId
        })
    });

    return res.json();
}

async function sendEmailNotification(ticketId, type) {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/send_email`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({
            ticket_id: ticketId,
            notification_type: type
        })
    });

    return res.json();
}

async function getAnalytics() {
    const token = localStorage.getItem("token");

    const res = await fetch(`${BASE_URL}/admin/analytics`, {
        headers: {
            "Authorization": `Bearer ${token}`
        }
    });

    return res.json();
}