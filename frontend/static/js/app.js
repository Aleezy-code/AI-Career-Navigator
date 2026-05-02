// 1. RESUME UPLOAD FUNCTION
async function uploadResume() {
    const fileInput = document.getElementById("file");
    const uploadBtn = document.getElementById("uploadBtn");
    
    if (!fileInput.files[0]) {
        alert("Please select a PDF file first!");
        return;
    }

    // UI update: Loading state dikhana
    uploadBtn.innerHTML = "Analyzing... ⏳";
    uploadBtn.disabled = true;

    let formData = new FormData();
    formData.append("file", fileInput.files[0]);

    // Token nikalna (Login ke waqt save kiya tha)
    const token = localStorage.getItem("token");

    try {
        let res = await fetch("http://127.0.0.1:5000/analyze", {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${token}` // JWT Token bhejna zaroori hai
            },
            body: formData
        });

        let result = await res.json();

        if (res.ok) {
            // Data save karna taake results.html par dikha saken
            localStorage.setItem("analysis_result", JSON.stringify(result.data));
            window.location.href = "/result"; // Backend route par redirect
        } else {
            alert("Error: " + (result.error || "Upload failed"));
        }
    } catch (error) {
        console.error("Upload Error:", error);
        alert("Server is not responding. Make sure Backend is running!");
    } finally {
        // Button wapis normal karna
        uploadBtn.innerHTML = "Upload & Analyze";
        uploadBtn.disabled = false;
    }
}

// 2. DASHBOARD DATA FETCHING
async function loadDashboard() {
    const token = localStorage.getItem("token");
    if (!token) {
        window.location.href = "/login";
        return;
    }

    try {
        // Analytics data mangwana
        const res = await fetch("http://127.0.0.1:5000/analytics/api/user-stats", {
            headers: { "Authorization": `Bearer ${token}` }
        });
        const data = await res.json();

        if (res.ok) {
            // Dashboard UI update karne ka logic yahan aayega
            document.getElementById("userName").innerText = data.username || "User";
            // Agar chart hai toh uska source update karein
            if(data.chart_url) {
                document.getElementById("skillChart").src = data.chart_url;
            }
        }
    } catch (err) {
        console.log("Dashboard load error:", err);
    }
}