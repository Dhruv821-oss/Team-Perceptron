document.getElementById("loginForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const role = document.getElementById("role").value;

    const res = await login(email, password, role);

    if (res.success) {
        localStorage.setItem("token", res.token);
        localStorage.setItem("role", role);

        // redirect based on role
        if (role === "admin") {
            window.location.href = "admin.html";
        } else {
            window.location.href = "dashboard.html";
        }
    } else {
        document.getElementById("message").innerText = "Login failed";
    }
});

function logout() {
    localStorage.clear();
    window.location.href = "index.html";
}


function checkAuth(requiredRole = null) {
    const token = localStorage.getItem("token");
    const role = localStorage.getItem("role");

    if (!token) {
        window.location.href = "index.html";
        return;
    }

    if (requiredRole && role !== requiredRole) {
        alert("Unauthorized access");
        window.location.href = "index.html";
    }
}